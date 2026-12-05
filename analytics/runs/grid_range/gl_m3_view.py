"""
Grid-Range m3 (бриф `agent/factory/briefs/Grid_Range_ML_2026-10.md` §10.1(б)): отчёт «как во FreqUI» из сделок единого результата freqtrade по каждому узлу.

    bash runs/run_py_ml.sh analytics/runs/grid_range/gl_m3_view.py --map merge_map.json [--tags m3_n01 …] [--suffix ""]

По узлу: таблица по месяцам (Σ, сделок, PF, просадка месяца — максимальное падение кривой дневного P&L закрытий внутри месяца, доля стопов) и метрики:
Σ IS 2022–2025 / 2026 / всего, USDT/год, PF IS и по годам, maxDD IS и даты пика / дна, Calmar (USDT/год ÷ maxDD IS), Sharpe / Sortino по дням (дневной P&L ÷ K, ×√365),
матожидание сделки, средняя длительность, лучший / худший месяц и день, пик позиций и маржи (по ордерам), K = пик маржи IS + 2 × maxDD IS, доход %/год на K.
PNG `out/m3/png/grid_m3_equity_<№><suffix>.png`: эквити по дням (2022-01 → 2026-09) и просадка. Выход: out/m3/view_<тег>.md, out/m3/view_summary<suffix>.md / .csv.
Рисование — matplotlib из /pylib (смонтирован только для чтения; добавляется в конец sys.path — библиотеки образа приоритетнее).
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from typing import Dict, List

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gl_m3_common import IS_YEARS, T_IS0, T_IS1, daily, load_ft, max_dd, peaks, pf  # noqa: E402

OUT = "/home/dev/trade/analytics/runs/grid_range/out"
D0 = pd.Timestamp("2022-01-01", tz="UTC")
D1 = pd.Timestamp("2026-10-01", tz="UTC")


def month_table(tr: pd.DataFrame, d: pd.Series) -> pd.DataFrame:
    rows = []
    for m, g in tr.groupby(tr["close"].dt.to_period("M")):
        dm = d[(d.index >= m.start_time.tz_localize("UTC")) & (d.index <= m.end_time.tz_localize("UTC"))]
        c = dm.cumsum()
        mdd = float((np.maximum.accumulate(np.r_[0.0, c.values]) - np.r_[0.0, c.values]).max())
        rows.append({"month": str(m), "S": float(g["profit_abs"].sum()), "N": len(g), "PF": pf(g["profit_abs"]), "DDm": mdd,
                     "stops": float(g["is_stop"].mean())})
    return pd.DataFrame(rows)


def node_metrics(tag: str, tr: pd.DataFrame, words: str) -> Dict:
    didx = pd.date_range(D0, D1 - pd.Timedelta(days=1), freq="D", tz="UTC")
    d = daily(tr, didx)
    d_is = d[d.index < T_IS1]
    t_is = tr[tr["year"].isin(IS_YEARS)]
    t26 = tr[tr["year"] == 2026]
    dd, t_hi, t_lo = max_dd(d_is)
    dd26, _, t_lo26 = max_dd(d[d.index >= T_IS1])
    mpk, ppk = peaks(tr, T_IS0, T_IS1)
    mpk_all, ppk_all = peaks(tr)
    usd_yr = float(t_is["profit_abs"].sum()) / len(IS_YEARS)
    K = mpk + 2.0 * dd
    r = d_is / K if K > 0 else d_is * np.nan
    sharpe = float(r.mean() / r.std(ddof=1) * np.sqrt(365)) if r.std(ddof=1) > 0 else float("nan")
    down = np.sqrt(float((np.minimum(r, 0.0) ** 2).mean()))
    sortino = float(r.mean() / down * np.sqrt(365)) if down > 0 else float("nan")
    mt = month_table(tr, d)
    dur_h = (tr["close"] - tr["open"]).dt.total_seconds() / 3600.0
    day_all = d[d != 0]
    res = {"tag": tag, "words": words, "N_IS": len(t_is), "N_yr": len(t_is) / len(IS_YEARS), "S_IS": float(t_is["profit_abs"].sum()), "usd_yr": usd_yr,
           "usd_yr_pair": usd_yr / max(1, tr["pair"].nunique()), "PF_IS": pf(t_is["profit_abs"]),
           **{f"PF{y}": pf(t_is.loc[t_is["year"] == y, "profit_abs"]) for y in IS_YEARS},
           **{f"S{y}": float(t_is.loc[t_is["year"] == y, "profit_abs"].sum()) for y in IS_YEARS},
           "DD_IS": dd, "DD_hi": str(t_hi.date()) if t_hi is not None else "", "DD_lo": str(t_lo.date()) if t_lo is not None else "",
           "calmar": usd_yr / dd if dd > 0 else float("nan"), "sharpe": sharpe, "sortino": sortino,
           "exp": float(t_is["profit_abs"].mean()) if len(t_is) else float("nan"), "dur_h": float(dur_h.mean()),
           "stops_IS": float(t_is["is_stop"].mean()) if len(t_is) else float("nan"),
           "best_m": mt.loc[mt["S"].idxmax(), "month"], "best_m_S": float(mt["S"].max()), "worst_m": mt.loc[mt["S"].idxmin(), "month"],
           "worst_m_S": float(mt["S"].min()), "best_d": str(day_all.idxmax().date()), "best_d_S": float(day_all.max()),
           "worst_d": str(day_all.idxmin().date()), "worst_d_S": float(day_all.min()), "neg_months_IS": int((mt[mt["month"] < "2026"]["S"] < 0).sum()),
           "months_IS": int((mt["month"] < "2026").sum()), "pos_peak": ppk, "margin_peak": mpk, "pos_peak_all": ppk_all, "margin_peak_all": mpk_all,
           "K": K, "roc": 100.0 * usd_yr / K if K > 0 else float("nan"), "S2026": float(t26["profit_abs"].sum()), "N2026": len(t26),
           "PF2026": pf(t26["profit_abs"]), "DD2026": dd26, "S_all": float(tr["profit_abs"].sum()), "N_all": len(tr)}
    return {"m": res, "months": mt, "daily": d}


def plot(num: int, res: Dict, d: pd.Series, path: str, title_extra: str = "") -> None:
    sys.path.append("/pylib")
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    c = d.cumsum()
    ddc = c - c.cummax().clip(lower=0)
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(13, 7.5), sharex=True, gridspec_kw={"height_ratios": [3, 1.3]})
    x = c.index.tz_convert(None)
    a1.plot(x, c.values, color="#1f5fbf", lw=1.4)
    a1.axvspan(pd.Timestamp("2026-01-01"), x[-1], color="#f2e6c9", alpha=0.6, lw=0)
    a1.axhline(0, color="#888888", lw=0.6)
    for y in (2023, 2024, 2025, 2026):
        a1.axvline(pd.Timestamp(f"{y}-01-01"), color="#cccccc", lw=0.6)
        a2.axvline(pd.Timestamp(f"{y}-01-01"), color="#cccccc", lw=0.6)
    m = res
    a1.set_title(f"Grid m3 № {num}{title_extra} · {m['words']}", fontsize=11, loc="left")
    txt = (f"IS 2022–2025: Σ {m['S_IS']:+.0f} USDT · {m['usd_yr']:+.0f}/год · PF {m['PF_IS']:.2f} · maxDD {m['DD_IS']:.0f} ({m['DD_lo']}) · "
           f"пик маржи {m['margin_peak']:.0f} · K {m['K']:.0f} · доход {m['roc']:.1f} %/год\n"
           f"2026 (янв–сен, фон): Σ {m['S2026']:+.0f}, сделок {m['N2026']}, PF {m['PF2026']:.2f} · Sharpe {m['sharpe']:.2f} · Sortino {m['sortino']:.2f} · Calmar {m['calmar']:.2f}")
    a1.text(0.01, 0.97, txt, transform=a1.transAxes, va="top", fontsize=8.5, bbox={"facecolor": "white", "alpha": 0.85, "edgecolor": "#dddddd"})
    a1.set_ylabel("накопленный P&L, USDT")
    a1.grid(alpha=0.25)
    a2.fill_between(x, ddc.values, 0, color="#d9534f", alpha=0.55, lw=0)
    a2.set_ylabel("просадка, USDT")
    a2.grid(alpha=0.25)
    fig.tight_layout()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    fig.savefig(path, dpi=110)
    plt.close(fig)


def fmt_pf(x: float) -> str:
    return "∞" if np.isinf(x) else ("—" if np.isnan(x) else f"{x:.2f}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--map", default="merge_map.json")
    ap.add_argument("--tags", nargs="*", default=None)
    ap.add_argument("--suffix", default="")
    ap.add_argument("--no-png", action="store_true")
    a = ap.parse_args()
    mp = json.load(open(os.path.join(OUT, "m3", a.map)))
    words = {r["num"]: r["words"] + " [" + r["tag"].replace("|", " · ") + "]" for r in json.load(open(os.path.join(OUT, "m2", "m2_ft_nodes.json")))}
    rows = []
    for r in mp:
        if not r.get("ok") or (a.tags and r["tag"] not in a.tags):
            continue
        num = int(r["tag"].split("_n")[1][:2])
        zp = r["zip"]
        tr, s = load_ft(zp)
        lev = sorted(set(float(x) for x in tr["leverage"].unique())) if "leverage" in tr else []
        res = node_metrics(r["tag"], tr, words.get(num, r["tag"]))
        m = res["m"]
        m.update({"num": num, "filename": r["filename"], "lev": "/".join(f"{x:g}" for x in lev)})
        rows.append(m)
        mt = res["months"]
        pf_y = " / ".join(fmt_pf(m["PF%d" % y]) for y in IS_YEARS)
        s_y = " / ".join("%+.0f" % m["S%d" % y] for y in IS_YEARS)
        m["pf_y"], m["s_y"] = pf_y, s_y
        L = [f"# Grid m3 № {num}{a.suffix} — {m['words']}", "",
             f"Единый результат freqtrade `{r['filename']}` ({r['strategy']}, 36 пар, плечо {m['lev']}, стейк 100 на ногу); P&L по дню закрытия; IS = 2022–2025, 2026 — январь–сентябрь.", "",
             "## Метрики", "",
             "| показатель | значение |", "|---|---|",
             f"| Σ IS / USDT в год / на пару в год | {m['S_IS']:+.0f} / {m['usd_yr']:+.0f} / {m['usd_yr_pair']:+.1f} |",
             f"| PF IS · по годам 2022 / 23 / 24 / 25 | {fmt_pf(m['PF_IS'])} · {pf_y} |",
             f"| Σ по годам 2022 / 23 / 24 / 25 | {s_y} |",
             f"| сделок IS (в год) | {m['N_IS']} ({m['N_yr']:.0f}) |",
             f"| maxDD IS (пик → дно) | {m['DD_IS']:.0f} ({m['DD_hi']} → {m['DD_lo']}) |",
             f"| Calmar (USDT/год ÷ maxDD) | {m['calmar']:.2f} |",
             f"| Sharpe / Sortino по дням (P&L ÷ K, ×√365) | {m['sharpe']:.2f} / {m['sortino']:.2f} |",
             f"| матожидание сделки IS, USDT | {m['exp']:+.2f} |",
             f"| средняя длительность, ч | {m['dur_h']:.1f} |",
             f"| доля стопов IS | {100 * m['stops_IS']:.1f} % |",
             f"| лучший / худший месяц | {m['best_m']} {m['best_m_S']:+.0f} / {m['worst_m']} {m['worst_m_S']:+.0f} |",
             f"| лучший / худший день | {m['best_d']} {m['best_d_S']:+.0f} / {m['worst_d']} {m['worst_d_S']:+.0f} |",
             f"| месяцев в минусе IS | {m['neg_months_IS']} из {m['months_IS']} |",
             f"| пик позиций / пик маржи IS (по ордерам) | {m['pos_peak']} / {m['margin_peak']:.0f} |",
             f"| K = пик маржи + 2 × maxDD IS · доход на K | {m['K']:.0f} · {m['roc']:.1f} %/год |",
             f"| 2026: Σ / сделок / PF / просадка | {m['S2026']:+.0f} / {m['N2026']} / {fmt_pf(m['PF2026'])} / {m['DD2026']:.0f} |", "",
             f"PNG: `user-data-ai/strategies/grid_m3_equity_{num:02d}{a.suffix}.png`", "",
             "## По месяцам", "", "| месяц | Σ USDT | сделок | PF | просадка месяца | доля стопов |", "|---|---:|---:|---:|---:|---:|"]
        for q in mt.itertuples(index=False):
            L.append(f"| {q.month} | {q.S:+.0f} | {q.N} | {fmt_pf(q.PF)} | {q.DDm:.0f} | {100 * q.stops:.0f} % |")
        open(os.path.join(OUT, "m3", f"view_{r['tag']}.md"), "w").write("\n".join(L) + "\n")
        if not a.no_png:
            plot(num, m, res["daily"], os.path.join(OUT, "m3", "png", f"grid_m3_equity_{num:02d}{a.suffix}.png"), a.suffix)
        print(f"{r['tag']}: Σ IS {m['S_IS']:+.0f} PF {m['PF_IS']:.2f} DD {m['DD_IS']:.0f} K {m['K']:.0f} roc {m['roc']:.1f} 2026 {m['S2026']:+.0f}")
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(OUT, "m3", f"view_summary{a.suffix}.csv"), index=False)
    L = ["| № | узел | Filename | сд./год | Σ IS | USDT/год (на пару) | PF IS | PF 22 / 23 / 24 / 25 | maxDD IS (дно) | Calmar | Sharpe / Sortino | ожид. сделки | "
         "ср. длит., ч | стопов | лучший / худший месяц | мес. в минусе | пик поз. / маржи | K | доход %/год | 2026 Σ (N, PF) |",
         "|---|---|---|---:|---:|---|---:|---|---|---:|---|---:|---:|---:|---|---:|---|---:|---:|---|"]
    for m in rows:
        L.append(f"| {m['num']} | {m['words']} | {m['filename']} | {m['N_yr']:.0f} | {m['S_IS']:+.0f} | {m['usd_yr']:+.0f} ({m['usd_yr_pair']:+.1f}) | {fmt_pf(m['PF_IS'])} | "
                 f"{m['pf_y']} | {m['DD_IS']:.0f} ({m['DD_lo']}) | {m['calmar']:.2f} | {m['sharpe']:.2f} / {m['sortino']:.2f} | "
                 f"{m['exp']:+.1f} | {m['dur_h']:.0f} | {100 * m['stops_IS']:.0f} % | {m['best_m']} {m['best_m_S']:+.0f} / {m['worst_m']} {m['worst_m_S']:+.0f} | "
                 f"{m['neg_months_IS']} / {m['months_IS']} | {m['pos_peak']} / {m['margin_peak']:.0f} | {m['K']:.0f} | {m['roc']:.1f} | "
                 f"{m['S2026']:+.0f} ({m['N2026']}, {fmt_pf(m['PF2026'])}) |")
    open(os.path.join(OUT, "m3", f"view_summary{a.suffix}.md"), "w").write("\n".join(L) + "\n")
    print("VIEW_OK")


if __name__ == "__main__":
    main()
