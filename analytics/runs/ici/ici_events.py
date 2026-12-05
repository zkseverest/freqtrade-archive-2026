#!/usr/bin/env python3
"""
ICI — ступень 0: события без денег (журнал `user-data-ai/strategies/ICI_Research.md` §2, §3a шаг 0).

run      по каждой паре × стороне × режиму × варианту сетапа: события (триггер по закрытому бару 2h, вход по open
         следующего бара, не чаще одного на 24 бара), ход через 12 / 24 / 48 ч в ATR14 со знаком стороны, MFE / MAE
         за 48 ч, издержки круга; плацебо (а) — случайные бары того же режима, (б) — случайные бары окна
         «режим + коррекция» той же численности по паре-году, D розыгрышей; суммы по парам → пул по годам.
summary  таблицы markdown: доля дней режима по годам; сетап × год (N, ход нетто, p95 плацебо б / а, вердикт гейта);
         пара × сетап × год — полные таблицы отдельным файлом.

Запуск (ВПС2, контейнер freqtrade, лимит памяти снаружи):
    python3 analytics/runs/ici/ici_events.py run --data <dir с *-2h-futures.feather> --out runs/ici/out
    python3 analytics/runs/ici/ici_events.py summary --out runs/ici/out
"""
from __future__ import annotations

import argparse
import pickle
import sys
import time
from collections import defaultdict
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from analytics.signals import ici_core as ic  # noqa: E402

PAIRS36: List[str] = [
    "1000SHIB", "1INCH", "AAVE", "ADA", "ARPA", "ATOM", "AVAX", "BAND", "BCH", "BNB", "BTC", "DASH", "DOGE", "DOT",
    "EGLD", "ENJ", "ETH", "FIL", "HBAR", "IOTA", "LINK", "LTC", "NEAR", "OP", "POL", "QTUM", "SOL", "SUI", "SUSHI",
    "TAO", "TRX", "UNI", "XLM", "XMR", "XRP", "ZEC",
]
HORIZONS = (6, 12, 24)                       # бары 2h: 12 / 24 / 48 ч
PRIMARY = ["S1_peak_fail", "S2_ma_pullback", "S3_flag", "S4a_hook_pivot", "S4b_hook_break", "S5_rsi_pb",
           "S6_inside_sq", "S7_fvg", "S7_ob", "S8_swing"]
# цикл 2 (бриф ICI_v2_2026-10.md): опорные варианты S9–S16 для таблиц пара × сетап × год
PRIMARY_V2 = ["S9_donch_rebreak", "S10_impulse_bar", "S11_recross", "S12_bb_squeeze", "S13_daily_level", "S14_three_bars",
              "S15_K2", "S15_K1", "S15_K3", "S15_K4", "S16_ext2", "S16_o12"]
IS_YEARS = (2022, 2023, 2024, 2025)


def load_pair(data_dir: Path, pair: str, tf: str) -> pd.DataFrame:
    """Чтение feather freqtrade: индекс — date (UTC), колонки OHLCV как float."""
    df = pd.read_feather(data_dir / f"{pair}_USDT_USDT-{tf}-futures.feather")
    df["date"] = pd.to_datetime(df["date"], utc=True)
    df = df.drop_duplicates("date").sort_values("date").set_index("date")
    return df[["open", "high", "low", "close", "volume"]].astype(float)


def run(a: argparse.Namespace) -> None:
    """Ступень 0 по всем парам; результаты — events.csv, placebo.csv (+ draws.pkl), regime_share.csv."""
    data_dir, out = Path(a.data), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    pairs = a.pairs.split(",") if a.pairs else PAIRS36
    regimes = a.regimes.split(",")
    sides = [(1, "long"), (-1, "short")] if a.sides == "long,short" else [((1, "long") if a.sides == "long" else (-1, "short"))]
    rng = np.random.default_rng(a.seed)
    y0, y1 = (int(x) for x in a.years.split("-"))
    rows: List[Dict] = []
    reg_rows: List[Dict] = []
    # накопители плацебо: ключ (side, regime, setup, year, kind) → {"fwd6": D-вектор сумм, ..., "cost": D-вектор, "n": int}
    acc: Dict[Tuple, Dict[str, np.ndarray]] = {}
    t_start = time.time()
    for pi, pair in enumerate(pairs):
        t0 = time.time()
        df = load_pair(data_dir, pair, a.tf)
        n = len(df)
        years = df.index.year.to_numpy()
        reg_d = ic.daily_regime_states(df)
        for kind in ic.REGIMES:
            if kind == "off":
                continue
            s = reg_d[kind]
            for y, g in s.groupby(s.index.year):
                if y0 <= y <= y1 and g.notna().any():
                    reg_rows.append({"pair": pair, "regime": kind, "year": int(y), "days": int(g.notna().sum()),
                                     "share_down": float((g == -1).mean()), "share_up": float((g == 1).mean())})
        reg_tf = ic.project_daily(reg_d, df.index)
        for sgn, side in sides:
            ctx = ic.build_context(df, sgn, a.tf)
            fw = ic.forward_all(ctx, HORIZONS)
            dets = ic.all_setups(ctx) if a.set == "v1" else ic.all_setups_v2(ctx)     # v1 — цикл 1 (регрессия бит-в-бит)
            if a.only:
                pref = tuple(x + "_" for x in a.only.split(","))
                dets = {k: v for k, v in dets.items() if k.startswith(pref)}
            in_years = (years >= y0) & (years <= y1)
            for reg in regimes:
                if reg == "off":
                    reg_ok = reg_tf["ema50_200"].notna().to_numpy()      # те же бары, что у опорного режима, без условия на знак
                else:
                    reg_ok = (reg_tf[reg].to_numpy() == sgn)
                allowed = reg_ok & fw["valid"] & in_years
                for name, (trig, armed) in dets.items():
                    ev = ic.select_events(trig, allowed)
                    if len(ev) == 0:
                        continue
                    for t in ev:
                        rows.append({
                            "pair": pair, "side": side, "regime": reg, "setup": name, "bar": int(t),
                            "date": df.index[t].strftime("%Y-%m-%d %H:%M"), "year": int(years[t]),
                            "fwd6": fw["fwd6"][t], "fwd12": fw["fwd12"][t], "fwd24": fw["fwd24"][t],
                            "mfe": fw["mfe"][t], "mae": fw["mae"][t], "cost": fw["cost"][t],
                            "vol_rank": ctx["vol_rank"][t], "atr_pct": ctx["atr"][t] / ctx["c"][t],
                        })
                    pop_b_mask = armed & allowed
                    for y in np.unique(years[ev]):
                        ne = int((years[ev] == y).sum())
                        ymask = years == y
                        for kind, pop in (("a", np.flatnonzero(allowed & ymask)), ("b", np.flatnonzero(pop_b_mask & ymask))):
                            if len(pop) == 0:
                                continue
                            smp = rng.choice(pop, size=(a.draws, ne), replace=True)
                            key = (side, reg, name, int(y), kind)
                            if key not in acc:
                                acc[key] = {f"fwd{h}": np.zeros(a.draws) for h in HORIZONS}
                                acc[key]["cost"] = np.zeros(a.draws)
                                acc[key]["n"] = 0
                            for h in HORIZONS:
                                acc[key][f"fwd{h}"] += fw[f"fwd{h}"][smp].sum(axis=1)
                            acc[key]["cost"] += fw["cost"][smp].sum(axis=1)
                            acc[key]["n"] += ne
        print(f"[{pi + 1}/{len(pairs)}] {pair}: {n} баров, событий всего {len(rows)}, {time.time() - t0:.1f} с", flush=True)
    ev_df = pd.DataFrame(rows)
    ev_df.to_csv(out / "events.csv", index=False)
    pd.DataFrame(reg_rows).to_csv(out / "regime_share.csv", index=False)
    plc_rows = []
    for (side, reg, name, y, kind), d in acc.items():
        for h in HORIZONS:
            net = (d[f"fwd{h}"] - d["cost"]) / d["n"]
            plc_rows.append({"side": side, "regime": reg, "setup": name, "year": y, "kind": kind, "h": h, "n": d["n"],
                             "p05": float(np.quantile(net, 0.05)), "p50": float(np.quantile(net, 0.5)),
                             "p95": float(np.quantile(net, 0.95)), "mean": float(net.mean())})
    pd.DataFrame(plc_rows).to_csv(out / "placebo.csv", index=False)
    with open(out / "draws.pkl", "wb") as f:
        pickle.dump(acc, f)
    print(f"готово: {len(ev_df)} событий, {len(plc_rows)} строк плацебо, {time.time() - t_start:.0f} с", flush=True)


# ----------------------------------------------------------------------------------------------
# summary
# ----------------------------------------------------------------------------------------------
def _fmt(x: float, d: int = 2) -> str:
    return "—" if (x is None or not np.isfinite(x)) else f"{x:+.{d}f}"


def summary(a: argparse.Namespace) -> None:
    """Markdown-сводка ступени 0 из events.csv / placebo.csv / regime_share.csv."""
    out = Path(a.out)
    ev = pd.read_csv(out / "events.csv")
    plc = pd.read_csv(out / "placebo.csv")
    rs = pd.read_csv(out / "regime_share.csv")
    for h in HORIZONS:
        ev[f"net{h}"] = ev[f"fwd{h}"] - ev["cost"]
    years_all = sorted(ev["year"].unique())
    md: List[str] = [f"# ICI ступень 0 — события без денег (сводка, {time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())})\n",
                     "Ход — в ATR14 бара триггера, со знаком стороны, от open следующего бара до закрытия через 12 / 24 / 48 ч, "
                     "**нетто** издержек круга 0.12 %. Плацебо (б) — случайные бары окна «режим + коррекция» той же численности "
                     "по паре-году, (а) — случайные бары того же режима; p95 — по пулу 36 пар. Гейт §2: ход нетто > 0 и > p95(б) "
                     "в ≥ 3 годах из 4 (2022–2025) на горизонте 24 ч **или** 48 ч.\n"]
    # A. доля дней режима
    md.append("## A. Доля дней режима по годам (среднее по парам; число пар с данными)\n")
    md.append("| режим | год | пар | доля дней «вниз» | доля дней «вверх» |\n|---|---|---|---|---|")
    for (reg, y), g in rs.groupby(["regime", "year"]):
        md.append(f"| {reg} | {y} | {len(g)} | {g['share_down'].mean():.2f} | {g['share_up'].mean():.2f} |")
    md.append("")
    # B. сетап × год
    plc_idx = plc.set_index(["side", "regime", "setup", "year", "kind", "h"])
    verdicts: List[Dict] = []
    for side in sorted(ev["side"].unique()):
        for reg in sorted(ev["regime"].unique()):
            sub = ev[(ev["side"] == side) & (ev["regime"] == reg)]
            if sub.empty:
                continue
            for h, lab in ((12, "24 ч"), (24, "48 ч")):
                md.append(f"## B. {side} · режим {reg} · ход через {lab} (нетто, ATR): ячейка = N · ход · p95(б) · p95(а)\n")
                md.append("| сетап | " + " | ".join(str(y) for y in years_all) + " | лет гейт (IS) |")
                md.append("|---|" + "---|" * (len(years_all) + 1))
                for name in sorted(sub["setup"].unique(), key=lambda s: (s.split("_")[0], s)):
                    cells, passed = [], 0
                    for y in years_all:
                        g = sub[(sub["setup"] == name) & (sub["year"] == y)]
                        if g.empty:
                            cells.append("—")
                            continue
                        m = g[f"net{h}"].mean()
                        try:
                            pb = plc_idx.loc[(side, reg, name, y, "b", h), "p95"]
                        except KeyError:
                            pb = np.nan
                        try:
                            pa = plc_idx.loc[(side, reg, name, y, "a", h), "p95"]
                        except KeyError:
                            pa = np.nan
                        ok = (m > 0) and np.isfinite(pb) and (m > pb)
                        if y in IS_YEARS and ok:
                            passed += 1
                        mark = "**" if ok else ""
                        cells.append(f"{len(g)} · {mark}{_fmt(m)}{mark} · {_fmt(pb)} · {_fmt(pa)}")
                    md.append(f"| {name} | " + " | ".join(cells) + f" | {passed}/4 |")
                    verdicts.append({"side": side, "regime": reg, "setup": name, "h": h, "years_pass": passed})
                md.append("")
    # C. сводный вердикт
    vd = pd.DataFrame(verdicts)
    md.append("## C. Вердикт гейта ступени 0 (лет из 4 IS, где ход нетто > 0 и > p95 плацебо (б); гейт = ≥ 3 на 24 ч или 48 ч)\n")
    md.append("| сторона | режим | сетап | 24 ч | 48 ч | гейт |\n|---|---|---|---|---|---|")
    if not vd.empty:
        pv = vd.pivot_table(index=["side", "regime", "setup"], columns="h", values="years_pass", aggfunc="first").reset_index()
        for _, r in pv.iterrows():
            p12, p24 = int(r.get(12, 0)), int(r.get(24, 0))
            gate = "✅" if max(p12, p24) >= 3 else "✗"
            md.append(f"| {r['side']} | {r['regime']} | {r['setup']} | {p12} | {p24} | {gate} |")
    md.append("")
    # D. профиль событий (IS 2022–2025)
    md.append("## D. Профиль событий, IS 2022–2025 (пул пар): N, доля ходов 48 ч > 0 нетто, средние MFE / MAE за 48 ч (ATR), средний ранг волы\n")
    md.append("| сторона | режим | сетап | N | WR48 | MFE | MAE | ранг ATR % | ход 48 ч нетто |\n|---|---|---|---|---|---|---|---|---|")
    is_ev = ev[ev["year"].isin(IS_YEARS)]
    for (side, reg, name), g in is_ev.groupby(["side", "regime", "setup"]):
        md.append(f"| {side} | {reg} | {name} | {len(g)} | {(g['net24'] > 0).mean():.2f} | {g['mfe'].mean():.2f} | {g['mae'].mean():.2f} | "
                  f"{g['vol_rank'].mean():.2f} | {_fmt(g['net24'].mean())} |")
    md.append("")
    (out / "summary.md").write_text("\n".join(md), encoding="utf-8")
    # E. полные таблицы пара × сетап × год (основные варианты)
    pm: List[str] = ["# ICI ступень 0 — пара × сетап × год (N · ход 48 ч нетто, ATR), основные варианты\n"]
    present = set(ev["setup"].unique())
    prim = [x for x in PRIMARY + PRIMARY_V2 if x in present]
    for side in sorted(ev["side"].unique()):
        for reg in sorted(ev["regime"].unique()):
            for y in years_all:
                sub = ev[(ev["side"] == side) & (ev["regime"] == reg) & (ev["year"] == y) & (ev["setup"].isin(prim))]
                if sub.empty:
                    continue
                pm.append(f"## {side} · {reg} · {y}\n")
                pm.append("| пара | " + " | ".join(prim) + " |")
                pm.append("|---|" + "---|" * len(prim))
                for pair in sorted(sub["pair"].unique()):
                    cells = []
                    for name in prim:
                        g = sub[(sub["pair"] == pair) & (sub["setup"] == name)]
                        cells.append("—" if g.empty else f"{len(g)} · {_fmt(g['net24'].mean())}")
                    pm.append(f"| {pair} | " + " | ".join(cells) + " |")
                pm.append("")
    (out / "pairs_table.md").write_text("\n".join(pm), encoding="utf-8")
    print(f"сводка: {out / 'summary.md'}; пары: {out / 'pairs_table.md'}")


def main() -> None:
    ap = argparse.ArgumentParser(description="ICI ступень 0 — события без денег")
    sp = ap.add_subparsers(dest="cmd", required=True)
    r = sp.add_parser("run")
    r.add_argument("--data", required=True)
    r.add_argument("--out", required=True)
    r.add_argument("--pairs", default="")
    r.add_argument("--tf", default="2h")
    r.add_argument("--regimes", default="ema50_200,off")
    r.add_argument("--sides", default="long,short")
    r.add_argument("--draws", type=int, default=200)
    r.add_argument("--seed", type=int, default=42)
    r.add_argument("--years", default="2022-2026")
    r.add_argument("--set", default="v1", choices=("v1", "v2"), help="v1 — сетапы S1–S8 (цикл 1), v2 — S9–S16 (цикл 2)")
    r.add_argument("--only", default="", help="префиксы сетапов через запятую (например S15)")
    s = sp.add_parser("summary")
    s.add_argument("--out", required=True)
    a = ap.parse_args()
    {"run": run, "summary": summary}[a.cmd](a)


if __name__ == "__main__":
    main()
