"""
Grid-Range m3 (бриф `agent/factory/briefs/Grid_Range_ML_2026-10.md` §10.4): портфели Grid + MR-Range (основа — `analytics/runs/portfolio/pf_compare_grid.py`).

    bash runs/run_py_m3.sh analytics/runs/grid_range/gl_m3_portfolio.py

Ряды:
- Grid — единые результаты freqtrade № 1, 2, 6, 9 (плечо 3: `merge_map.json`; плечо 5 / 10: `merge_map_lev.json`);
- MR — эталоны ботов ВПС3 `mr_range/backtest_results/mr/`: bot41 = r10_m30 + oos_r10_m30; bot42 = aqlive_bot41; bot43 = v8_bot35_all1_s42 (плечо 10, как в ботах).

Окно варианта — пересечение периодов его рядов. Метрики:
- P&L по дню закрытия (дни / недели / месяцы); корреляции недель и месяцев с нулевой моделью циклических сдвигов (p95 |corr|);
- пик маржи суммы — по ордерам всех рядов на одной оси;
- maxDD суммы (дневной); капитал K1 = пик маржи + maxDD (агент 08) и K2 = пик маржи + 2 × maxDD (пользователь); экономия общего K2 против суммы раздельных;
- доход %/год на K2 и на K1;
- одна пара в один час: доля часов позиции Grid, когда пара открыта и у MR, в ту же / в противоположную сторону. Противоположная — конфликт режима one-way: нужны суб-аккаунты или
  разведение пар.

Критерий выбора: доход на общий K2 при maxDD суммы ≤ худшего maxDD частей. Выход: out/m3/portfolio.md / .csv.
"""
from __future__ import annotations

import json
import os
import sys
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gl_m3_common import daily, load_ft, max_dd, peak_of_sum  # noqa: E402

OUT = "/home/dev/trade/analytics/runs/grid_range/out"
MR = "/home/dev/trade/backtest_results_mr/mr"
GRID_NUMS = [1, 2, 6, 9]
VARIANTS: List[Tuple[str, List[str]]] = [
    ("П-а", ["G1", "bot42"]), ("П-а", ["G2", "bot42"]), ("П-а", ["G1", "bot41"]), ("П-а", ["G2", "bot41"]),
    ("П-б", ["G6", "bot43"]), ("П-б", ["G9", "bot43"]),
    ("П-в", ["G1", "G6", "bot42", "bot43"]),
]


def corr_null(x: pd.Series, y: pd.Series, min_shift: int) -> Tuple[float, float, int]:
    m = (x != 0) | (y != 0)
    x, y = x[m], y[m]
    n = len(x)
    if n < 12:
        return float("nan"), float("nan"), n
    r = float(np.corrcoef(x, y)[0, 1])
    null = [abs(np.corrcoef(x, np.roll(y.values, k))[0, 1]) for k in range(min_shift, n - min_shift)]
    return r, float(np.quantile(null, 0.95)) if null else float("nan"), n


def occupancy(tr: pd.DataFrame, h0: pd.Timestamp, n_h: int) -> Dict[str, np.ndarray]:
    """Позиции по часам на пару: +1 лонг, −1 шорт, 0 нет."""
    occ: Dict[str, np.ndarray] = {}
    for r in tr.itertuples(index=False):
        a = int((r.open - h0) / pd.Timedelta(hours=1))
        b = int(np.ceil((r.close - h0) / pd.Timedelta(hours=1)))
        a, b = max(a, 0), min(max(b, a + 1), n_h)
        if b <= a:
            continue
        arr = occ.setdefault(r.pb, np.zeros(n_h, dtype=np.int8))
        arr[a:b] = -1 if r.is_short else 1
    return occ


def main() -> None:
    m3 = {r["tag"]: r for r in json.load(open(os.path.join(OUT, "m3", "merge_map.json")))}
    mlv = {r["tag"]: r for r in json.load(open(os.path.join(OUT, "m3", "merge_map_lev.json")))} if os.path.exists(os.path.join(OUT, "m3", "merge_map_lev.json")) else {}
    S: Dict[str, pd.DataFrame] = {}
    for n in GRID_NUMS:
        for lev in (3, 5, 10):
            tag = f"m3_n{n:02d}" if lev == 3 else f"m3_l{lev:02d}_n{n:02d}"
            src = m3 if lev == 3 else mlv
            if tag in src and src[tag].get("ok"):
                S[f"G{n}x{lev}"] = load_ft(src[tag]["zip"])[0]
    S["bot41"] = load_ft([os.path.join(MR, "r10_m30.zip"), os.path.join(MR, "oos_r10_m30.zip")])[0].drop_duplicates(["pair", "open", "is_short"])
    S["bot42"] = load_ft(os.path.join(MR, "aqlive_bot41.zip"))[0]
    S["bot43"] = load_ft(os.path.join(MR, "v8_bot35_all1_s42.zip"))[0]
    lev_mr = {k: sorted(set(float(x) for x in S[k]["leverage"].unique())) for k in ("bot41", "bot42", "bot43")}
    L: List[str] = ["# Grid m3 §10.4 — портфели Grid + MR-Range (freqtrade; P&L по дню закрытия; маржа по ордерам; окно — пересечение периодов рядов)", ""]
    L += ["## Ряды (полный период каждого)", "", "| ряд | пар | сделок | период | плечо | Σ USDT | USDT/год | maxDD | пик маржи |", "|---|---:|---:|---|---|---:|---:|---:|---:|"]
    for k, tr in S.items():
        lo, hi = tr["open"].min().floor("D"), tr["close"].max().ceil("D")
        didx = pd.date_range(lo, hi, freq="D", tz="UTC")
        d = daily(tr, didx)
        yrs = (hi - lo).days / 365.25
        pk, _ = peak_of_sum([tr], lo, hi + pd.Timedelta(days=1))
        levs = "/".join(f"{x:g}" for x in sorted(set(float(x) for x in tr["leverage"].unique())))
        L.append(f"| {k} | {tr['pair'].nunique()} | {len(tr)} | {lo:%Y-%m-%d} → {hi:%Y-%m-%d} | {levs} | {tr['profit_abs'].sum():+.0f} | {tr['profit_abs'].sum() / yrs:+.0f} | "
                 f"{max_dd(d)[0]:.0f} | {pk:.0f} |")
    rows = []
    L += ["", "## Варианты (окно — пересечение периодов; K2 = пик маржи суммы + 2 × maxDD суммы; доход — USDT/год ÷ K)", "",
          "| вариант | состав | плечо Grid | окно | USDT/год | maxDD частей | maxDD суммы | ≤ худшей части | пик маржи частей → суммы | K1 общий | K2 общий | K2 раздельно | экономия K2 | "
          "доход на K2, %/год | доход на K1, %/год | corr нед. (p95 нуля) | corr мес. (p95 нуля) | пара в один час: та же / противоп. сторона |",
          "|---|---|---:|---|---:|---|---:|---|---|---:|---:|---:|---:|---:|---:|---|---|---|"]
    for name, comp in VARIANTS:
        for lev in (3, 5, 10):
            keys = [f"{c}x{lev}" if c.startswith("G") else c for c in comp]
            if any(k not in S for k in keys):
                continue
            lo = max(S[k]["open"].min() for k in keys).floor("D")
            hi = min(S[k]["close"].max() for k in keys).floor("D")
            if hi <= lo:
                continue
            didx = pd.date_range(lo, hi - pd.Timedelta(days=1), freq="D", tz="UTC")
            win = {k: S[k][(S[k]["close"] >= lo) & (S[k]["close"] < hi)] for k in keys}
            D = {k: daily(win[k], didx) for k in keys}
            tot = sum(D.values())
            yrs = (hi - lo).days / 365.25
            dds = [max_dd(D[k])[0] for k in keys]
            dd_sum = max_dd(tot)[0]
            pk_sum, pks = peak_of_sum([win[k] for k in keys], lo, hi)
            k1, k2 = pk_sum + dd_sum, pk_sum + 2 * dd_sum
            k2_sep = sum(p + 2 * q for p, q in zip(pks, dds))
            usd = float(tot.sum()) / yrs
            g = [k for k in keys if k.startswith("G")]
            m = [k for k in keys if not k.startswith("G")]
            dg, dm = sum(D[k] for k in g), sum(D[k] for k in m)
            rw, pw, _ = corr_null(dg.resample("W-MON").sum(), dm.resample("W-MON").sum(), 4)
            rm, pm, _ = corr_null(dg.resample("MS").sum(), dm.resample("MS").sum(), 2)
            n_h = int((hi - lo) / pd.Timedelta(hours=1))
            og = [occupancy(win[k], lo, n_h) for k in g]
            om = [occupancy(win[k], lo, n_h) for k in m]
            tot_h = same = opp = 0
            for oG in og:
                for p, arr in oG.items():
                    pos = arr != 0
                    tot_h += int(pos.sum())
                    for oM in om:
                        if p in oM:
                            b = oM[p]
                            same += int((pos & (b == arr)).sum())
                            opp += int((pos & (b != 0) & (b != arr)).sum())
            gg_opp = gg_h = 0                                          # Grid ↔ Grid (П-в: № 1 обе стороны и № 6 только лонг на одной паре)
            for i1 in range(len(og)):
                for i2 in range(i1 + 1, len(og)):
                    for p, a1 in og[i1].items():
                        if p in og[i2]:
                            a2 = og[i2][p]
                            gg_h += int(((a1 != 0) & (a2 != 0)).sum())
                            gg_opp += int(((a1 != 0) & (a2 != 0) & (a1 != a2)).sum())
            r = {"variant": name, "comp": " + ".join(keys), "lev": lev, "lo": str(lo.date()), "hi": str(hi.date()), "usd_yr": usd, "dds": dds, "dd_sum": dd_sum,
                 "gg_h": gg_h, "gg_opp": gg_opp,
                 "dd_ok": dd_sum <= max(dds) + 1e-9, "pks": pks, "pk_sum": pk_sum, "K1": k1, "K2": k2, "K2_sep": k2_sep, "save": 1 - k2 / k2_sep if k2_sep > 0 else float("nan"),
                 "roc2": 100 * usd / k2 if k2 > 0 else float("nan"), "roc1": 100 * usd / k1 if k1 > 0 else float("nan"), "cw": rw, "cw95": pw, "cm": rm, "cm95": pm,
                 "same": same / tot_h if tot_h else float("nan"), "opp": opp / tot_h if tot_h else float("nan")}
            rows.append(r)
            L.append(f"| {name} | {r['comp']} | {lev} | {lo:%Y-%m} → {hi:%Y-%m} | {usd:+.0f} | {', '.join(f'{x:.0f}' for x in dds)} | {dd_sum:.0f} | {'✓' if r['dd_ok'] else '✗'} | "
                     f"{', '.join(f'{x:.0f}' for x in pks)} → {pk_sum:.0f} | {k1:.0f} | {k2:.0f} | {k2_sep:.0f} | {100 * r['save']:.0f} % | {r['roc2']:.1f} | {r['roc1']:.1f} | "
                     f"{rw:+.2f} ({pw:.2f}) | {rm:+.2f} ({pm:.2f}) | {100 * r['same']:.1f} % / {100 * r['opp']:.1f} %"
                     + (f"; Grid ↔ Grid: общих часов {gg_h}, противоп. {gg_opp}" if len(og) > 1 else "") + " |")
            print(L[-1], flush=True)
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(OUT, "m3", "portfolio.csv"), index=False)
    ok = df[df["dd_ok"]].sort_values("roc2", ascending=False)
    L += ["", f"Плечо MR в эталонах: {lev_mr}.", "", "## Лучшие по критерию (доход на K2 при maxDD суммы ≤ худшей части)", ""]
    for r in ok.head(5).itertuples(index=False):
        L.append(f"- {r.variant} {r.comp} (плечо Grid {r.lev}): {r.usd_yr:+.0f} USDT/год, K2 {r.K2:.0f} → {r.roc2:.1f} %/год, maxDD суммы {r.dd_sum:.0f}, экономия K2 {100 * r.save:.0f} %, "
                 f"противоположные позиции {100 * r.opp:.1f} % часов Grid")
    md = "\n".join(L)
    open(os.path.join(OUT, "m3", "portfolio.md"), "w").write(md + "\n")
    print("PORTFOLIO_OK")


if __name__ == "__main__":
    main()
