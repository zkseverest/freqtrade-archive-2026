#!/usr/bin/env python3
"""
Extrema_Swing цикл 3 — ступень z0: события семи медвежьих сетапов Z1–Z7 без денег (бриф `agent/factory/briefs/Extrema_Swing_v3_2026-10.md`
§2 z0; журнал `user-data-ai/strategies/Extrema_Swing_Research.md` §1a.4). Детекторы — `analytics/signals/extrema_core.z_detect`
(одна точка истины для стенда и движка); логика событий и плацебо — как ступень 0 ICI (`analytics/runs/ici/ici_events.py`).

run      по каждой паре × варианту сетапа: события (триггер по закрытому бару, вход по open следующего бара, не чаще одного на
         48 ч), ход через 24 / 48 / 96 ч в ATR14 бара триггера со знаком шорта, MFE / MAE за 48 ч, издержки круга 0.12 %;
         плацебо (а) — случайные бары того же режима (у сетапов без режима — любой бар), (б) — случайные бары окна сетапа
         (`armed` детектора) той же численности по паре-году, D розыгрышей; суммы по парам → пул по годам.
summary  таблицы: вариант × год (N, ход нетто, p95 плацебо (б) / (а), вердикт гейта); N / год / пару; пара × вариант × год;
         Z6 — BTC / ETH / SOL отдельно.
Гейт z0 (бриф §2, как ICI §2): ход нетто > 0 и > p95 (б) в ≥ 3 годах из 4 (2022–2025) на одном из горизонтов 24 / 48 / 96 ч.

Запуск (ВПС2, контейнер, лимит памяти снаружи):
    python3 analytics/runs/extrema/z_events.py run --data <dir> --out runs/extrema/z0
    python3 analytics/runs/extrema/z_events.py summary --out runs/extrema/z0
"""
from __future__ import annotations

import argparse
import json
import pickle
import sys
import time
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from analytics.runs.ici.ici_events import PAIRS36, load_pair  # noqa: E402
from analytics.signals import extrema_core as xc  # noqa: E402
from analytics.signals import ici_core as ic  # noqa: E402
from analytics.signals import mr_core as mc  # noqa: E402

# опорные варианты + по одному соседу на главной оси (бриф §2 z0): (сетап, вариант, ТФ входа)
Z0_VARIANTS: List[Tuple[str, str, str]] = [
    ("Z1", "ref", "2h"), ("Z1", "M:e200d", "2h"),
    ("Z2", "ref", "2h"), ("Z2", "f:0.0003", "2h"),
    ("Z3", "ref", "2h"), ("Z3", "L:zz", "2h"),
    ("Z4", "ref", "1h"), ("Z4", "ref", "2h"),
    ("Z5", "ref", "2h"), ("Z5", "imp:0.07", "2h"),
    ("Z6", "ref", "2h"), ("Z6", "L:h20d", "2h"),
    ("Z7", "ref", "2h"), ("Z7", "rise:0.15", "2h"),
]
# ось ТФ входа (решение пользователя 23.10: 15m / 30m / 1h / 2h; длинные средние Z1 и RSI 4h Z2 — на своих ТФ): те же сетапы и варианты
# на ТФ --tf; у Z4 ТФ — сам вариант, сосед по главной оси на новом ТФ не нужен
Z0_SETVARS: List[Tuple[str, str]] = [("Z1", "ref"), ("Z1", "M:e200d"), ("Z2", "ref"), ("Z2", "f:0.0003"), ("Z3", "ref"), ("Z3", "L:zz"),
                                     ("Z4", "ref"), ("Z5", "ref"), ("Z5", "imp:0.07"), ("Z6", "ref"), ("Z6", "L:h20d"), ("Z7", "ref"),
                                     ("Z7", "rise:0.15")]
HORIZON_H: Tuple[int, ...] = (24, 48, 96)
HOLD_H: int = 48                      # MFE / MAE за 48 ч и минимальный зазор между событиями
YEARS: Tuple[int, ...] = (2022, 2023, 2024, 2025, 2026)
IS_YEARS: Tuple[int, ...] = (2022, 2023, 2024, 2025)
HTF_SRC_TF: str = "2h"                # источник старших ТФ (день / 4h / неделя) для ТФ входа ≠ 2h — история с 2020 (#44)


def hbars(hours: int, tf: str) -> int:
    """Часы → бары ТФ (`mr_core.BARS_PER_DAY` — одно место для стенда и детекторов, #43)."""
    return int(round(hours * mc.bars_per_day(tf) / 24))


def label(setup: str, var: str, tf: str) -> str:
    return f"{setup}|{var}|{tf}"


def read_funding_raw(data_dir: Path, pair: str) -> pd.DataFrame | None:
    p = data_dir / f"{pair}_USDT_USDT-1h-funding_rate.feather"
    return pd.read_feather(p) if p.exists() else None


def short_forward(zc: Dict, tf: str) -> Dict[str, np.ndarray]:
    """Ход после бара в знаковом пространстве шорта (`ici_core.forward_all`; горизонты 24 / 48 / 96 ч в барах ТФ)."""
    o, h, l, c = zc["o"], zc["h"], zc["l"], zc["c"]
    ctx = {"n": zc["n"], "cl": -c, "hi": -l, "lo": -h, "op": -o, "o": o, "atr": zc["atr"]}
    hb = tuple(hbars(H, tf) for H in HORIZON_H)
    fw = ic.forward_all(ctx, hb, hold=hbars(HOLD_H, tf))
    return {"valid": fw["valid"], "cost": fw["cost"], "mfe": fw["mfe"], "mae": fw["mae"],
            **{f"f{H}": fw[f"fwd{b}"] for H, b in zip(HORIZON_H, hb)}}


def first_year(pair: str) -> int:
    return max(YEARS[0], xc.FIRST_YEAR.get(pair, YEARS[0]))


def run(a: argparse.Namespace) -> None:
    data_dir, out = Path(a.data), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    pairs = a.pairs.split(",") if a.pairs else PAIRS36
    allv = Z0_VARIANTS if not a.tf else [(s, v, a.tf) for s, v in Z0_SETVARS]
    variants = [v for v in allv if not a.only or v[0] in a.only.split(",")]
    rng = np.random.default_rng(a.seed)
    rows: List[Dict] = []
    acc: Dict[Tuple, Dict] = {}
    t_start = time.time()
    for pi, pair in enumerate(pairs):
        t0 = time.time()
        fund = read_funding_raw(data_dir, pair)
        fy = first_year(pair)
        for tf in sorted({v[2] for v in variants}):
            df = load_pair(data_dir, pair, tf)
            zc = xc.z_context(df, tf, fund, None if tf == HTF_SRC_TF else load_pair(data_dir, pair, HTF_SRC_TF))
            fw = short_forward(zc, tf)
            years = df.index.year.to_numpy()
            in_years = (years >= fy) & (years <= YEARS[-1])
            gap = hbars(HOLD_H, tf)
            for setup, var, vtf in variants:
                if vtf != tf:
                    continue
                lab = label(setup, var, tf)
                d = xc.z_detect(zc, setup, var, -1)
                reg = d["regime"] if d["regime"] is not None else np.ones(zc["n"], dtype=bool)
                allowed = fw["valid"] & in_years & reg
                ev = ic.select_events(d["trig"], allowed, gap)
                for t in ev:
                    rows.append({"pair": pair, "var": lab, "bar": int(t), "date": df.index[t].strftime("%Y-%m-%d %H:%M"),
                                 "year": int(years[t]), **{f"f{H}": fw[f"f{H}"][t] for H in HORIZON_H},
                                 "mfe": fw["mfe"][t], "mae": fw["mae"][t], "cost": fw["cost"][t],
                                 "stop_atr": (-zc["c"][t] - d["stop_s"][t]) / zc["atr"][t]})
                pop_b = d["armed"] & allowed
                for y in np.unique(years[ev]) if len(ev) else []:
                    ne = int((years[ev] == y).sum())
                    ym = years == y
                    for kind, pop in (("a", np.flatnonzero(allowed & ym)), ("b", np.flatnonzero(pop_b & ym))):
                        if len(pop) == 0:
                            continue
                        smp = rng.choice(pop, size=(a.draws, ne), replace=True)
                        key = (lab, int(y), kind)
                        if key not in acc:
                            acc[key] = {**{f"f{H}": np.zeros(a.draws) for H in HORIZON_H}, "cost": np.zeros(a.draws), "n": 0}
                        for H in HORIZON_H:
                            acc[key][f"f{H}"] += fw[f"f{H}"][smp].sum(axis=1)
                        acc[key]["cost"] += fw["cost"][smp].sum(axis=1)
                        acc[key]["n"] += ne
        print(f"[{pi + 1}/{len(pairs)}] {pair}: событий всего {len(rows)}, {time.time() - t0:.1f} с", flush=True)
    pd.DataFrame(rows).to_csv(out / "events.csv", index=False)
    plc = []
    for (lab, y, kind), dd in acc.items():
        for H in HORIZON_H:
            net = (dd[f"f{H}"] - dd["cost"]) / dd["n"]
            plc.append({"var": lab, "year": y, "kind": kind, "h": H, "n": dd["n"], "p50": float(np.quantile(net, 0.5)),
                        "p95": float(np.quantile(net, 0.95)), "mean": float(net.mean())})
    pd.DataFrame(plc).to_csv(out / "placebo.csv", index=False)
    with open(out / "draws.pkl", "wb") as f:
        pickle.dump(acc, f)
    print(f"готово: {len(rows)} событий, {time.time() - t_start:.0f} с", flush=True)
    (out / "z0.done").write_text("ok", encoding="utf-8")


def _fmt(x: float, d: int = 2) -> str:
    return "—" if (x is None or not np.isfinite(x)) else f"{x:+.{d}f}"


def summary(a: argparse.Namespace) -> None:
    out = Path(a.out)
    ev = pd.read_csv(out / "events.csv")
    plc = pd.read_csv(out / "placebo.csv").set_index(["var", "year", "kind", "h"])
    for H in HORIZON_H:
        ev[f"n{H}"] = ev[f"f{H}"] - ev["cost"]
    order = {f"{s}|{v}": i for i, (s, v) in enumerate(Z0_SETVARS)}
    labs = sorted(set(ev["var"]), key=lambda x: (order.get("|".join(x.split("|")[:2]), 99), x.split("|")[2]))
    md: List[str] = [f"# Extrema цикл 3 — z0: события сетапов Z1–Z7 без денег ({time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())})\n",
                     "Шорт; ход — в ATR14 бара триггера от open следующего бара до закрытия через 24 / 48 / 96 ч, **нетто** издержек круга 0.12 %; "
                     "события не чаще одного на 48 ч на пару. Плацебо (б) — случайные бары окна сетапа той же численности по паре-году, (а) — "
                     "случайные бары того же режима (у сетапов без режима — любой бар); 200 розыгрышей, p95 по пулу 36 пар. "
                     "Гейт: ход нетто > 0 и > p95 (б) в ≥ 3 годах из 4 (2022–2025) на одном из горизонтов.\n"]
    verdict: Dict[str, Dict] = {}
    for H in HORIZON_H:
        md.append(f"## Ход через {H} ч (нетто, ATR): ячейка = N · ход · p95 (б) · p95 (а); **жирным** — ход > 0 и > p95 (б)\n")
        md.append("| вариант | " + " | ".join(str(y) for y in YEARS) + " | лет гейт (IS) |")
        md.append("|---|" + "---|" * (len(YEARS) + 1))
        for lab in labs:
            cells, passed = [], 0
            for y in YEARS:
                g = ev[(ev["var"] == lab) & (ev["year"] == y)]
                if g.empty:
                    cells.append("—")
                    continue
                m = g[f"n{H}"].mean()
                pb = plc["p95"].get((lab, y, "b", H), np.nan)
                pa = plc["p95"].get((lab, y, "a", H), np.nan)
                ok = bool(m > 0 and np.isfinite(pb) and m > pb)
                passed += int(ok and y in IS_YEARS)
                mk = "**" if ok else ""
                cells.append(f"{len(g)} · {mk}{_fmt(m)}{mk} · {_fmt(pb)} · {_fmt(pa)}")
            md.append(f"| {lab} | " + " | ".join(cells) + f" | {passed}/4 |")
            verdict.setdefault(lab, {})[str(H)] = passed
        md.append("")
    md.append("## Вердикт z0 (лет из 4 IS: ход > 0 и > p95 (б); гейт — ≥ 3 на одном горизонте)\n")
    md.append("| вариант | N IS | N / год / пару (IS) | пар с событиями | 24 ч | 48 ч | 96 ч | гейт |\n|---|---|---|---|---|---|---|---|")
    for lab in labs:
        g = ev[(ev["var"] == lab) & ev["year"].isin(IS_YEARS)]
        npairs = g["pair"].nunique()
        nppy = len(g) / max(1, npairs) / len(IS_YEARS)
        v = verdict[lab]
        gate = max(v.values()) >= 3
        verdict[lab]["gate"] = bool(gate)
        verdict[lab]["n_is"] = int(len(g))
        md.append(f"| {lab} | {len(g)} | {nppy:.1f} | {npairs} | {v['24']} | {v['48']} | {v['96']} | {'✅' if gate else '✗'} |")
    md.append("")
    md.append("## Профиль событий IS 2022–2025: доля ходов 48 ч > 0 нетто, MFE / MAE за 48 ч (ATR), средний структурный стоп (ATR от close триггера), "
              "издержки круга 0.12 % в ATR ТФ входа и их доля в среднем |ходе 48 ч| брутто\n")
    md.append("| вариант | N | WR48 | MFE | MAE | стоп, ATR | ход 48 ч | издержки, ATR | доля издержек в |ходе 48 ч| |\n|---|---|---|---|---|---|---|---|---|")
    for lab in labs:
        g = ev[(ev["var"] == lab) & ev["year"].isin(IS_YEARS)]
        if len(g):
            share = g["cost"].mean() / g["f48"].abs().mean() if g["f48"].abs().mean() > 0 else float("nan")
            md.append(f"| {lab} | {len(g)} | {(g['n48'] > 0).mean():.2f} | {g['mfe'].mean():.2f} | {g['mae'].mean():.2f} | "
                      f"{g['stop_atr'].mean():.2f} | {_fmt(g['n48'].mean())} | {g['cost'].mean():.3f} | {100 * share:.1f} % |")
    md.append("")
    md.append("## Z6 отдельно: BTC / ETH / SOL (N · ход 48 ч нетто по годам)\n")
    md.append("| вариант | пара | " + " | ".join(str(y) for y in YEARS) + " |\n|---|---|" + "---|" * len(YEARS))
    for lab in [x for x in labs if x.startswith("Z6")]:
        for pair in ("BTC", "ETH", "SOL"):
            cells = []
            for y in YEARS:
                g = ev[(ev["var"] == lab) & (ev["pair"] == pair) & (ev["year"] == y)]
                cells.append("—" if g.empty else f"{len(g)} · {_fmt(g['n48'].mean())}")
            md.append(f"| {lab} | {pair} | " + " | ".join(cells) + " |")
    md.append("")
    (out / "summary_z0.md").write_text("\n".join(md), encoding="utf-8")
    (out / "verdict_z0.json").write_text(json.dumps(verdict, ensure_ascii=False, indent=1), encoding="utf-8")
    pm: List[str] = ["# Extrema цикл 3 — z0: пара × вариант × год (N · ход 48 ч нетто, ATR)\n"]
    for lab in labs:
        sub = ev[ev["var"] == lab]
        pm.append(f"## {lab}\n")
        pm.append("| пара | " + " | ".join(str(y) for y in YEARS) + " |")
        pm.append("|---|" + "---|" * len(YEARS))
        for pair in sorted(sub["pair"].unique()):
            cells = []
            for y in YEARS:
                g = sub[(sub["pair"] == pair) & (sub["year"] == y)]
                cells.append("—" if g.empty else f"{len(g)} · {_fmt(g['n48'].mean())}")
            pm.append(f"| {pair} | " + " | ".join(cells) + " |")
        pm.append("")
    (out / "pairs_z0.md").write_text("\n".join(pm), encoding="utf-8")
    print("\n".join(md))


def main() -> None:
    ap = argparse.ArgumentParser(description="Extrema цикл 3 — z0 события Z1–Z7")
    sp = ap.add_subparsers(dest="cmd", required=True)
    r = sp.add_parser("run")
    r.add_argument("--data", required=True)
    r.add_argument("--out", required=True)
    r.add_argument("--pairs", default="")
    r.add_argument("--only", default="", help="сетапы через запятую (Z1,Z2,…)")
    r.add_argument("--tf", default="", help="ТФ входа для всех сетапов (15m / 30m / 1h / 2h); пусто — набор Z0_VARIANTS (2h + Z4 1h)")
    r.add_argument("--draws", type=int, default=200)
    r.add_argument("--seed", type=int, default=42)
    s = sp.add_parser("summary")
    s.add_argument("--out", required=True)
    a = ap.parse_args()
    {"run": run, "summary": summary}[a.cmd](a)


if __name__ == "__main__":
    main()
