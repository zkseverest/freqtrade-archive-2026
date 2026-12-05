#!/usr/bin/env python3
"""
Extrema_Swing — P1 «факты свинга»: остаётся ли ход после подтверждения экстремума (бриф §3 P1; без денег).

run      по паре × ТФ (2h, 4h) × детектору (`extrema_core.DETECTORS`): ноги P_i → P_{i+1} и их «торговля» (вход open[c_i + 1],
         выход open[c_{i+1} + 1]); аннотации (не фильтры): дневной режим EMA50/200, ранг ATR % 365 д, знак фандинга, час
         входа, размер предыдущей ноги; плацебо (2) — случайные входы той же частоты и медианного удержания со случайной
         стороной (D розыгрышей); опорные строки B&H и 200-SMA TSMOM (дневные закрытия) по паре × году.
placebo  плацебо (1): ряды 2h / 4h перемешаны блоками по 5 дней внутри года (`extrema_core.block_shuffle`), тот же
         конвейер; на розыгрыш — медиана capture ratio пула по ТФ × детектору × стороне × году.
summary  таблицы: гейт P1 (пре-регистрация §6 журнала), пул по годам, плацебо, опорные строки, аннотации, пара × год.

Запуск (ВПС2, контейнер, --memory 2000m --cpus 2):
    python3 analytics/runs/extrema/p1_swing.py run --data <dir> --out runs/extrema/p1
    python3 analytics/runs/extrema/p1_swing.py placebo --data <dir> --out runs/extrema/p1 --draws 200 --workers 2
    python3 analytics/runs/extrema/p1_swing.py summary --out runs/extrema/p1
"""
from __future__ import annotations

import argparse
import json
import multiprocessing as mp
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

TFS = ("2h", "4h")
YEARS = (2022, 2023, 2024, 2025, 2026)
IS_YEARS = (2022, 2023, 2024, 2025)
SIDES = (("all", 0), ("long", 1), ("short", -1))
MIN_LEGS_PAIR = 10                       # пара-год входит в долю «≥ 60 % пар», если у неё ≥ 10 ног (пре-регистрация §6)
REF_DETS = ("zz20hl", "ext6")


def _first_year(pair: str) -> int:
    return max(YEARS[0], xc.FIRST_YEAR.get(pair, YEARS[0]))


def _read_funding(data_dir: Path, pair: str, index: pd.DatetimeIndex) -> np.ndarray:
    p = data_dir / f"{pair}_USDT_USDT-1h-funding_rate.feather"
    if not p.exists():
        return np.full(len(index), np.nan)
    return xc.funding_on_bars(pd.read_feather(p), index)


# ----------------------------------------------------------------------------------------------
# run
# ----------------------------------------------------------------------------------------------
def _bench(df2h: pd.DataFrame, pair: str) -> List[Dict]:
    """B&H и 200-SMA TSMOM (дневные закрытия, позиция ±1 со следующего дня, издержки 0.06 % за единицу смены позиции)."""
    d = df2h["close"].resample("1D").last().dropna()
    sma = d.rolling(200, min_periods=200).mean()
    pos = np.sign(d - sma).where(sma.notna())
    ret = d.pct_change()
    pos_prev = pos.shift(1)                                    # позиция дня D определена на закрытии D−1
    turn = (pos_prev - pos_prev.shift(1)).abs().fillna(0.0)
    ts = (pos_prev * ret - 0.0006 * turn).where(pos_prev.notna())
    out = []
    fy = _first_year(pair)
    for y in YEARS:
        if y < fy:
            continue
        dy = d[d.index.year == y]
        if len(dy) < 30:
            continue
        prev = d[d.index.year < y]
        base = prev.iloc[-1] if len(prev) else dy.iloc[0]
        out.append({"pair": pair, "year": y, "bh_pct": float(dy.iloc[-1] / base - 1.0),
                    "tsmom_pct": float(ts[ts.index.year == y].sum()), "days": int(len(dy))})
    return out


def run(a: argparse.Namespace) -> None:
    data, out = Path(a.data), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    pairs = a.pairs.split(",") if a.pairs else PAIRS36
    rng = np.random.default_rng(a.seed)
    all_legs: List[pd.DataFrame] = []
    bench: List[Dict] = []
    plc2: Dict[Tuple, Dict[str, np.ndarray]] = {}
    t0 = time.time()
    for tf in TFS:
        bpd = mc.bars_per_day(tf)
        for pi, pair in enumerate(pairs):
            df = load_pair(data, pair, tf)
            n = len(df)
            atr = mc.atr(df, 14).to_numpy(float)
            o, c = df["open"].to_numpy(float), df["close"].to_numpy(float)
            years = df.index.year.to_numpy()
            fy = _first_year(pair)
            reg = ic.project_daily(ic.daily_regime_states(df), df.index)["ema50_200"].to_numpy(float)
            vrank = mc.rolling_rank(pd.Series(atr / c, index=df.index), 365 * bpd, 90 * bpd).to_numpy(float)
            fund = _read_funding(data, pair, df.index)
            hours = df.index.hour.to_numpy()
            if tf == "2h":
                bench += _bench(df, pair)
            for det in xc.DETECTORS:
                lg = xc.legs(df, xc.pivots(df, det, atr), atr)
                if lg.empty:
                    continue
                cc, ee = lg["c"].to_numpy(), lg["e"].to_numpy()
                lg["year"] = years[cc]
                lg["L_prev"] = lg["L"].shift(1)
                lg["reg"] = reg[cc]                                   # дневной режим на баре подтверждения (−1 / +1 / NaN)
                lg["reg_with"] = reg[cc] * lg["s"].to_numpy()         # +1 — нога по режиму, −1 — против
                lg["vrank"] = vrank[cc]
                lg["fund"] = fund[cc]
                lg["hour"] = hours[ee]
                lg["date"] = df.index[ee].strftime("%Y-%m-%d %H:%M")
                lg = lg[(lg["year"] >= fy) & (lg["year"] <= YEARS[-1])]
                lg.insert(0, "det", det)
                lg.insert(0, "tf", tf)
                lg.insert(0, "pair", pair)
                all_legs.append(lg)
                # плацебо (2): случайные входы той же частоты и медианного удержания, случайная сторона
                for y in np.unique(lg["year"]):
                    g = lg[lg["year"] == y]
                    ny, hm = len(g), int(max(1, round(float(g["hold"].median()))))
                    pop = np.flatnonzero((years == y) & (np.arange(n) >= 1) & (np.arange(n) + hm < n))
                    pop = pop[np.isfinite(atr[pop - 1])]
                    if len(pop) == 0:
                        continue
                    smp = rng.choice(pop, size=(a.draws, ny), replace=True)
                    sg = rng.choice((-1.0, 1.0), size=(a.draws, ny))
                    aa = atr[smp - 1]
                    net = sg * (o[smp + hm] - o[smp]) / aa - xc.COST_RT * o[smp] / aa
                    key = (tf, det, int(y))
                    if key not in plc2:
                        plc2[key] = {"sum": np.zeros(a.draws), "pos": np.zeros(a.draws), "n": 0}
                    plc2[key]["sum"] += net.sum(axis=1)
                    plc2[key]["pos"] += (net > 0).sum(axis=1)
                    plc2[key]["n"] += ny
            print(f"[{tf} {pi + 1}/{len(pairs)}] {pair}: {n} баров, {time.time() - t0:.0f} с", flush=True)
    legs_df = pd.concat(all_legs, ignore_index=True)
    legs_df.to_parquet(out / "legs.parquet", index=False)
    pd.DataFrame(bench).to_csv(out / "bench.csv", index=False)
    with open(out / "plc2.pkl", "wb") as f:
        pickle.dump(plc2, f)
    print(f"run готово: ног {len(legs_df)}, {time.time() - t0:.0f} с", flush=True)


# ----------------------------------------------------------------------------------------------
# placebo (1)
# ----------------------------------------------------------------------------------------------
_DATA: Dict[Tuple[str, str], pd.DataFrame] = {}


def _one_draw(draw: int, seed: int) -> List[Dict]:
    rng = np.random.default_rng(seed + 1000 * draw)
    acc: Dict[Tuple[str, str], List[pd.DataFrame]] = {}
    for (tf, pair), df in _DATA.items():
        dfs = xc.block_shuffle(df, rng, tf)
        atr = mc.atr(dfs, 14).to_numpy(float)
        years = dfs.index.year.to_numpy()
        fy = _first_year(pair)
        for det in xc.DETECTORS:
            lg = xc.legs(dfs, xc.pivots(dfs, det, atr), atr, full=False)
            if lg.empty:
                continue
            y = years[lg["c"].to_numpy()]
            m = (y >= fy) & (y <= YEARS[-1])
            acc.setdefault((tf, det), []).append(pd.DataFrame({"y": y[m], "s": lg["s"].to_numpy()[m], "cr": lg["cr"].to_numpy()[m],
                                                                "net": lg["net"].to_numpy()[m]}))
    rows = []
    for (tf, det), parts in acc.items():
        g = pd.concat(parts, ignore_index=True)
        for side, sv in SIDES:
            gs = g if sv == 0 else g[g["s"] == sv]
            for y, gy in gs.groupby("y"):
                rows.append({"draw": draw, "tf": tf, "det": det, "side": side, "year": int(y), "n": len(gy),
                             "med": float(gy["cr"].median()), "mean": float(gy["cr"].mean()),
                             "pos": float((gy["cr"] > 0).mean()), "net_mean": float(gy["net"].mean())})
    return rows


def _worker(args: Tuple[int, int]) -> List[Dict]:
    return _one_draw(*args)


def placebo(a: argparse.Namespace) -> None:
    data, out = Path(a.data), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    pairs = a.pairs.split(",") if a.pairs else PAIRS36
    for tf in TFS:
        for pair in pairs:
            _DATA[(tf, pair)] = load_pair(data, pair, tf)
    t0 = time.time()
    rows: List[Dict] = []
    tasks = [(d, a.seed) for d in range(a.draws)]
    with mp.get_context("fork").Pool(a.workers) as pool:
        for k, r in enumerate(pool.imap_unordered(_worker, tasks)):
            rows += r
            if (k + 1) % 10 == 0 or k == 0:
                print(f"плацебо (1): {k + 1}/{a.draws} розыгрышей, {time.time() - t0:.0f} с", flush=True)
                pd.DataFrame(rows).to_csv(out / "plc1_partial.csv", index=False)
    pd.DataFrame(rows).to_csv(out / "plc1.csv", index=False)
    print(f"placebo готово: {len(rows)} строк, {time.time() - t0:.0f} с", flush=True)


# ----------------------------------------------------------------------------------------------
# summary
# ----------------------------------------------------------------------------------------------
def _f(x: float, d: int = 2) -> str:
    return "—" if (x is None or not np.isfinite(x)) else f"{x:+.{d}f}"


def _spear(a: np.ndarray, b: np.ndarray) -> float:
    m = np.isfinite(a) & np.isfinite(b)
    if m.sum() < 10:
        return np.nan
    return float(pd.Series(a[m]).rank().corr(pd.Series(b[m]).rank()))


def summary(a: argparse.Namespace) -> None:
    out = Path(a.out)
    lg = pd.read_parquet(out / "legs.parquet")
    p1 = pd.read_csv(out / ("plc1.csv" if (out / "plc1.csv").exists() else "plc1_partial.csv"))
    with open(out / "plc2.pkl", "rb") as f:
        plc2 = pickle.load(f)
    bench = pd.read_csv(out / "bench.csv")
    n_draws = int(p1["draw"].nunique())
    md: List[str] = [f"# Extrema_Swing P1 — факты свинга ({time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())})\n",
                     "Нога P_i → P_{i+1}; «торговля ноги»: вход open[c_i + 1], выход open[c_{i+1} + 1] (переворот на подтверждении). "
                     "cr = нетто / L (нетто в ATR14[c_i] за вычетом 0.12 % круга; L = |p_{i+1} − p_i| / ATR14[idx_i]) — формула брифа; "
                     f"плацебо (1) — блоки 5 дней внутри года, {n_draws} розыгрышей; пара в доле «≥ 60 %» — при ≥ {MIN_LEGS_PAIR} ног в году.\n"]
    # A. гейт
    gate_rows = []
    md.append("## A. Гейт P1: по годам IS ячейка = медиана cr пула · доля пар с медианой > 0 · p95 плацебо (1); ✓ — все три условия\n")
    md.append("| ТФ | детектор | сторона | " + " | ".join(str(y) for y in YEARS) + " | лет IS | гейт |")
    md.append("|---|---|---|" + "---|" * (len(YEARS) + 2))
    for tf in TFS:
        for det in xc.DETECTORS:
            for side, sv in SIDES:
                g = lg[(lg["tf"] == tf) & (lg["det"] == det)]
                if sv != 0:
                    g = g[g["s"] == sv]
                cells, passed = [], 0
                for y in YEARS:
                    gy = g[g["year"] == y]
                    if gy.empty:
                        cells.append("—")
                        continue
                    med = float(gy["cr"].median())
                    pm = gy.groupby("pair")["cr"].agg(["median", "size"])
                    pm = pm[pm["size"] >= MIN_LEGS_PAIR]
                    share = float((pm["median"] > 0).mean()) if len(pm) else np.nan
                    pp = p1[(p1["tf"] == tf) & (p1["det"] == det) & (p1["side"] == side) & (p1["year"] == y)]["med"]
                    p95 = float(pp.quantile(0.95)) if len(pp) else np.nan
                    ok = (med > 0) and np.isfinite(share) and share >= 0.6 and np.isfinite(p95) and med > p95
                    if y in IS_YEARS and ok:
                        passed += 1
                    cells.append(f"{'✓ ' if ok else ''}{_f(med, 3)} · {share:.2f} · {_f(p95, 3)}")
                    gate_rows.append({"tf": tf, "det": det, "side": side, "year": y, "med": med, "share": share, "p95": p95, "ok": ok,
                                      "n": len(gy)})
                verdict = "✅" if passed >= 3 else "✗"
                md.append(f"| {tf} | {det} | {side} | " + " | ".join(cells) + f" | {passed}/4 | {verdict} |")
    md.append("")
    gdf = pd.DataFrame(gate_rows)
    gdf.to_csv(out / "gate_rows.csv", index=False)
    # B. пул по годам — ключевые факты
    md.append("## B. Пул по годам (обе стороны): N ног · медиана L (ATR) · медиана длительности ноги / удержания (бары) · медиана cr · "
              "медиана cr в цене · доля нетто > 0 · медиана и среднее нетто (ATR) · медиана «съедено лагом» / «осталось до пивота» (ATR) · "
              "медиана MAE (ATR)\n")
    md.append("| ТФ | детектор | год | N | L | дл. / уд. | cr | cr цена | нетто>0 | нетто мед / ср | лаг | осталось | MAE |")
    md.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for tf in TFS:
        for det in xc.DETECTORS:
            for y in YEARS:
                g = lg[(lg["tf"] == tf) & (lg["det"] == det) & (lg["year"] == y)]
                if g.empty:
                    continue
                md.append(f"| {tf} | {det} | {y} | {len(g)} | {g['L'].median():.2f} | {g['dur'].median():.0f} / {g['hold'].median():.0f} | "
                          f"{_f(g['cr'].median(), 3)} | {_f(g['cr_px'].median(), 3)} | {(g['net'] > 0).mean():.2f} | "
                          f"{_f(g['net'].median())} / {_f(g['net'].mean())} | {_f(g['lag'].median())} | {_f(g['rem'].median())} | "
                          f"{g['mae'].median():.2f} |")
    md.append("")
    # C. вероятности длины и чередование
    md.append("## C. P(L ≥ k) и P(осталось после подтверждения ≥ k) при k 2 / 4 / 6 ATR; Спирмен соседних ног: длины L_i ↔ L_{i+1}, "
              "длительности (пул; пары по парам внутри пары)\n")
    md.append("| ТФ | детектор | год | P(L≥2/4/6) | P(ост≥2/4/6) | ρ длин | ρ длительностей |")
    md.append("|---|---|---|---|---|---|---|")
    for tf in TFS:
        for det in xc.DETECTORS:
            for y in YEARS:
                g = lg[(lg["tf"] == tf) & (lg["det"] == det) & (lg["year"] == y)].sort_values(["pair", "leg"])
                if g.empty:
                    continue
                nxt = g.groupby("pair")[["L", "dur"]].shift(-1)
                same = (g.groupby("pair")["leg"].shift(-1) == g["leg"] + 1).to_numpy()
                rl = _spear(g["L"].to_numpy()[same], nxt["L"].to_numpy()[same])
                rd = _spear(g["dur"].to_numpy(float)[same], nxt["dur"].to_numpy(float)[same])
                pl = "/".join(f"{(g['L'] >= k).mean():.2f}" for k in (2, 4, 6))
                pr = "/".join(f"{(g['rem'] >= k).mean():.2f}" for k in (2, 4, 6))
                md.append(f"| {tf} | {det} | {y} | {pl} | {pr} | {_f(rl)} | {_f(rd)} |")
    md.append("")
    # D. плацебо: (1) медиана cr и (2) среднее нетто
    md.append("## D. Плацебо, обе стороны: медиана cr реальная против p50 / p95 плацебо (1); среднее нетто (ATR) реальное против p50 / p95 "
              "плацебо (1) и (2) (случайные входы той же частоты и медианного удержания)\n")
    md.append("| ТФ | детектор | год | cr реал | cr плц1 p50 / p95 | нетто реал | нетто плц1 p50 / p95 | нетто плц2 p50 / p95 |")
    md.append("|---|---|---|---|---|---|---|---|")
    for tf in TFS:
        for det in xc.DETECTORS:
            for y in YEARS:
                g = lg[(lg["tf"] == tf) & (lg["det"] == det) & (lg["year"] == y)]
                pp = p1[(p1["tf"] == tf) & (p1["det"] == det) & (p1["side"] == "all") & (p1["year"] == y)]
                k2 = plc2.get((tf, det, y))
                if g.empty or pp.empty:
                    continue
                n2 = (f"{_f(np.quantile(k2['sum'] / k2['n'], 0.5))} / {_f(np.quantile(k2['sum'] / k2['n'], 0.95))}" if k2 else "—")
                md.append(f"| {tf} | {det} | {y} | {_f(g['cr'].median(), 3)} | {_f(pp['med'].quantile(0.5), 3)} / {_f(pp['med'].quantile(0.95), 3)} | "
                          f"{_f(g['net'].mean())} | {_f(pp['net_mean'].quantile(0.5))} / {_f(pp['net_mean'].quantile(0.95))} | {n2} |")
    md.append("")
    # E. опорные строки
    md.append("## E. Опорные строки по годам (медиана по парам, % цены без плеча): B&H, 200-SMA TSMOM (дневной), «торговля ног» "
              "Σ нетто % по паре за год — опорные детекторы\n")
    hdr = " | ".join(f"{tf} {d}" for tf in TFS for d in REF_DETS)
    md.append(f"| год | пар | B&H | TSMOM | {hdr} |")
    md.append("|---|---|---|---|" + "---|" * (len(TFS) * len(REF_DETS)))
    for y in YEARS:
        b = bench[bench["year"] == y]
        cells = []
        for tf in TFS:
            for d in REF_DETS:
                g = lg[(lg["tf"] == tf) & (lg["det"] == d) & (lg["year"] == y)]
                cells.append(f"{100 * g.groupby('pair')['net_pct'].sum().median():+.1f}" if len(g) else "—")
        md.append(f"| {y} | {len(b)} | {100 * b['bh_pct'].median():+.1f} | {100 * b['tsmom_pct'].median():+.1f} | " + " | ".join(cells) + " |")
    md.append("")
    # F. аннотации (опорные детекторы)
    lg["vt"] = pd.cut(lg["vrank"], [0, 1 / 3, 2 / 3, 1.0001], labels=["v1", "v2", "v3"])
    lg["fs"] = np.where(lg["fund"] < 0, "f<0", np.where(lg["fund"] >= 0, "f≥0", "нет"))
    lg["rg"] = np.where(lg["reg_with"] > 0, "по режиму", np.where(lg["reg_with"] < 0, "против", "нет"))
    lg["hb"] = pd.cut(lg["hour"], [-1, 5, 11, 17, 23], labels=["0–5", "6–11", "12–17", "18–23"])
    for (tf, det) in [(tf, d) for tf in TFS for d in REF_DETS]:
        g0 = lg[(lg["tf"] == tf) & (lg["det"] == det)].copy()
        q = g0["L_prev"].quantile([1 / 3, 2 / 3]).to_numpy()
        g0["pt"] = pd.cut(g0["L_prev"], [-np.inf, q[0], q[1], np.inf], labels=["мал", "сред", "бол"])
        md.append(f"## F. Аннотации {tf} {det}: медиана cr (N) по годам, стороны отдельно\n")
        md.append("| сторона | аннотация | значение | " + " | ".join(str(y) for y in YEARS) + " |")
        md.append("|---|---|---|" + "---|" * len(YEARS))
        for side, sv in SIDES[1:]:
            gs = g0[g0["s"] == sv]
            for col, lab in (("rg", "режим 50/200"), ("vt", "ранг волы"), ("fs", "фандинг"), ("hb", "час входа"), ("pt", "пред. нога")):
                for val in [v for v in (gs[col].dropna().unique()) if str(v) != "nan"]:
                    cells = []
                    for y in YEARS:
                        gy = gs[(gs["year"] == y) & (gs[col] == val)]
                        cells.append(f"{_f(gy['cr'].median(), 3)} ({len(gy)})" if len(gy) else "—")
                    md.append(f"| {side} | {lab} | {val} | " + " | ".join(cells) + " |")
        md.append("")
    (out / "summary.md").write_text("\n".join(md), encoding="utf-8")
    # G. пара × год × детектор × ТФ (медиана cr · N)
    pm: List[str] = ["# Extrema_Swing P1 — пара × год: медиана cr (N ног), обе стороны\n"]
    for tf in TFS:
        for det in xc.DETECTORS:
            g = lg[(lg["tf"] == tf) & (lg["det"] == det)]
            pm.append(f"## {tf} · {det}\n")
            pm.append("| пара | " + " | ".join(str(y) for y in YEARS) + " |")
            pm.append("|---|" + "---|" * len(YEARS))
            for pair in sorted(g["pair"].unique()):
                cells = []
                for y in YEARS:
                    gy = g[(g["pair"] == pair) & (g["year"] == y)]
                    cells.append(f"{_f(gy['cr'].median(), 3)} ({len(gy)})" if len(gy) else "—")
                pm.append(f"| {pair} | " + " | ".join(cells) + " |")
            pm.append("")
    (out / "pairs_table.md").write_text("\n".join(pm), encoding="utf-8")
    # вердикт
    vd = []
    for (tf, det, side), g in gdf.groupby(["tf", "det", "side"]):
        k = int(g[g["year"].isin(IS_YEARS)]["ok"].sum())
        vd.append({"tf": tf, "det": det, "side": side, "years_pass": k, "gate": k >= 3})
    vdf = pd.DataFrame(vd)
    (out / "gate.json").write_text(json.dumps({"draws": n_draws, "passed": vdf[vdf["gate"]].to_dict("records"),
                                               "rows": vdf.to_dict("records")}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"сводка: {out / 'summary.md'}; прошли гейт: {int(vdf['gate'].sum())} из {len(vdf)}")


def main() -> None:
    ap = argparse.ArgumentParser(description="Extrema_Swing P1 — факты свинга")
    sp = ap.add_subparsers(dest="cmd", required=True)
    for name in ("run", "placebo"):
        r = sp.add_parser(name)
        r.add_argument("--data", required=True)
        r.add_argument("--out", required=True)
        r.add_argument("--pairs", default="")
        r.add_argument("--draws", type=int, default=200)
        r.add_argument("--seed", type=int, default=42)
        r.add_argument("--workers", type=int, default=2)
    s = sp.add_parser("summary")
    s.add_argument("--out", required=True)
    a = ap.parse_args()
    {"run": run, "placebo": placebo, "summary": summary}[a.cmd](a)


if __name__ == "__main__":
    main()
