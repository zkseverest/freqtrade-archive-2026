"""
Grid 1h / 4h, часть 4, блок R (бриф `agent/factory/briefs/Grid_1h4h_P4_2026-10.md` §2.6): устойчивость узла «в разных боковиках» — разбивка сделок IS 2022–2025 (по дате входа)
на 16 кварталов, на типы рынка по BTC за квартал (рост > +15 %, падение < −15 %, боковик — между) и на терцили волатильности рынка (медиана дневного ATR14 % 36 пар, среднее за
квартал); по сегменту — N, Σ, PF по сторонам; доля кварталов с PF ≥ 0.9 (кварталы с ≥ 10 сделками; ориентир ≥ 80 %); стабильность знака по парам (доля пар с Σ > 0 в ≥ 3 годах из 4);
2026 по месяцам и сторонам.
    bash runs/grid_1h4h_p4/run_py.sh analytics/runs/grid_range/gs_seg.py --nodes s_6ea1:10 s_6ea9:6 --out s_8/seg --title "…"
"""
from __future__ import annotations

import argparse
import json
import os
from typing import Dict, List

import numpy as np
import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"
DATA = "/home/dev/trade/user-data-ai/data/binance/futures"
PAIRS = ("1000SHIB 1INCH AAVE ADA ARPA ATOM AVAX BAND BCH BNB BTC DASH DOGE DOT EGLD ENJ ETH FIL HBAR IOTA LINK LTC NEAR OP "
         "POL QTUM SOL SUI SUSHI TAO TRX UNI XLM XMR XRP ZEC").split()
YEARS = [2022, 2023, 2024, 2025]


def pf(x: np.ndarray) -> float:
    g, l = x[x > 0].sum(), -x[x < 0].sum()
    return float(g / l) if l > 0 else (float("inf") if g > 0 else float("nan"))


def market_quarters() -> pd.DataFrame:
    """Квартал → доходность BTC за квартал (%), рыночная волатильность (медиана дневного ATR14 % по парам, среднее за квартал)."""
    btc = pd.read_feather(f"{DATA}/BTC_USDT_USDT-1h-futures.feather")
    btc["date"] = pd.to_datetime(btc["date"], utc=True)
    d = btc.set_index("date")["close"].resample("1D").last()
    q = d.resample("QS").agg(["first", "last"])
    q["ret"] = 100 * (q["last"] / q["first"] - 1)
    atrs = []
    for p in PAIRS:
        path = f"{DATA}/{p}_USDT_USDT-1h-futures.feather"
        if not os.path.exists(path):
            continue
        x = pd.read_feather(path, columns=["date", "high", "low", "close"])
        x["date"] = pd.to_datetime(x["date"], utc=True)
        dd = x.set_index("date").resample("1D").agg({"high": "max", "low": "min", "close": "last"}).dropna()
        tr = pd.concat([dd["high"] - dd["low"], (dd["high"] - dd["close"].shift()).abs(), (dd["low"] - dd["close"].shift()).abs()], axis=1).max(axis=1)
        atrs.append((100 * tr.ewm(alpha=1 / 14, adjust=False).mean() / dd["close"]).rename(p))
    A = pd.concat(atrs, axis=1).median(axis=1)
    q["vol"] = A.resample("QS").mean()
    q.index = q.index.to_period("Q")
    return q[["ret", "vol"]]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--nodes", nargs="+", required=True, help="run:node[=подпись]")
    ap.add_argument("--out", required=True)
    ap.add_argument("--title", default="")
    a = ap.parse_args()
    mq = market_quarters()
    isq = mq[(mq.index.year >= 2022) & (mq.index.year <= 2025)].copy()
    isq["type"] = np.where(isq["ret"] > 15, "рост", np.where(isq["ret"] < -15, "падение", "боковик"))
    t1, t2 = isq["vol"].quantile([1 / 3, 2 / 3])
    isq["vterc"] = np.where(isq["vol"] <= t1, "низкая", np.where(isq["vol"] <= t2, "средняя", "высокая"))
    L = [f"# {a.title or a.out}", "", "Кварталы IS (BTC за квартал, рыночная волатильность — медиана дневного ATR14 % 36 пар):", "",
         "| квартал | BTC % | тип | ATR % рынка | терциль |", "|---|---:|---|---:|---|"]
    for qq, r in isq.iterrows():
        L.append(f"| {qq} | {r['ret']:+.0f} | {r['type']} | {r['vol']:.2f} | {r['vterc']} |")
    L.append("")
    rows = []
    for spec in a.nodes:
        rn, lab = (spec.split("=", 1) + [""])[:2]
        run, node = rn.split(":")
        tags_p = os.path.join(BASE, f"nodes_{run}_tags.json")
        if not lab:
            lab = json.load(open(tags_p))[int(node)] if os.path.exists(tags_p) else rn
        t = pd.read_feather(os.path.join(BASE, "out", run, "trades.feather"))
        t = t[t["node"] == int(node)].copy()
        t["open"] = pd.to_datetime(t["open"], utc=True)
        t["q"] = t["open"].dt.tz_localize(None).dt.to_period("Q")
        ti = t[t["open"].dt.year.between(2022, 2025)]
        L += [f"## {rn} — {lab}", "", "| сегмент | обе: N · Σ · PF | лонг: N · Σ · PF | шорт: N · Σ · PF |", "|---|---|---|---|"]

        def cell(x: pd.DataFrame) -> str:
            return f"{len(x)} · {x['pnl'].sum():+.0f} · {pf(x['pnl'].values):.2f}" if len(x) else "—"
        share = {}
        for side, sv in (("обе", None), ("лонг", 1), ("шорт", -1)):
            tt = ti if sv is None else ti[ti["side"] == sv]
            qs = [pf(g["pnl"].values) for _, g in tt.groupby("q") if len(g) >= 10]
            share[side] = (sum(1 for v in qs if v >= 0.9), len(qs))
        for qq in isq.index:
            seg = ti[ti["q"] == qq]
            L.append(f"| {qq} ({isq.loc[qq, 'type']}, {isq.loc[qq, 'vterc']}) | {cell(seg)} | {cell(seg[seg['side'] == 1])} | {cell(seg[seg['side'] == -1])} |")
        for col, vals in (("type", ("рост", "падение", "боковик")), ("vterc", ("низкая", "средняя", "высокая"))):
            for v in vals:
                qs = isq.index[isq[col] == v]
                seg = ti[ti["q"].isin(qs)]
                L.append(f"| **{'тип' if col == 'type' else 'волатильность'}: {v}** ({len(qs)} кв.) | {cell(seg)} | {cell(seg[seg['side'] == 1])} | {cell(seg[seg['side'] == -1])} |")
        t6 = t[t["open"].dt.year == 2026].copy()
        t6["m"] = t6["open"].dt.month
        for m, g in t6.groupby("m"):
            L.append(f"| 2026-{m:02d} | {cell(g)} | {cell(g[g['side'] == 1])} | {cell(g[g['side'] == -1])} |")
        py = ti.groupby(["pair", ti["open"].dt.year])["pnl"].sum().unstack()
        stab = float((py.gt(0).sum(axis=1) >= 3).mean()) if len(py) else float("nan")
        L += ["", f"Кварталов с PF ≥ 0.9 (≥ 10 сделок): обе {share['обе'][0]} / {share['обе'][1]}, лонг {share['лонг'][0]} / {share['лонг'][1]}, шорт {share['шорт'][0]} / "
              f"{share['шорт'][1]}; пар с Σ > 0 в ≥ 3 годах из 4: {100 * stab:.0f} % ({len(py)} пар).", ""]
        rows.append({"node": rn, "label": lab, **{f"q_ok_{k}": v[0] for k, v in share.items()}, **{f"q_n_{k}": v[1] for k, v in share.items()}, "pair_stab": stab})
    os.makedirs(os.path.dirname(os.path.join(BASE, "out", a.out)), exist_ok=True)
    pd.DataFrame(rows).to_csv(os.path.join(BASE, "out", a.out + ".csv"), index=False)
    with open(os.path.join(BASE, "out", a.out + ".md"), "w") as f:
        f.write("\n".join(L) + "\n")
    print(f"готово: out/{a.out}.md ({len(rows)} узлов)")


if __name__ == "__main__":
    main()
