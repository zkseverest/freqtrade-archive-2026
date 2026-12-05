#!/usr/bin/env python3
"""MACross-2H §28.2 — альтернативы узкому набору (вопрос пользователя 15.09.2026: «это оптимальный набор по профиту
и PF? рассматривал другие варианты? почему нет DASH?»).

Кандидаты: champ каждой пары (из p2_candidates.csv) + DASH base. Полный перебор всех шестёрок из 20 пар с гейтом
(C(20,6) = 38 760) по трём целям: (a) Кальмар; (b) минимальный годовой PF IS; (c) Σ IS при мин PF ≥ 1.5.
Плюс: greedy-Кальмар с весами риск-паритета на каждом шаге; D + DASH (champ / base) равные и RP; K = 7 и 8 жадно по мин PF.
Отчёт: топ-5 по каждой цели с 2026 (вне отбора) и признаком «DASH в наборе».
Запуск в docker (VPS-2): python3 /freqtrade/analytics/runs/_m2h_portfolio3.py
"""
from __future__ import annotations

import itertools
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, "/freqtrade/analytics/runs")
from _m2h_portfolio import IS_YEARS, daily_pnl, load_pair, max_dd, open_count  # noqa: E402
from _m2h_portfolio2 import metrics  # noqa: E402

ROOT = Path("/freqtrade/analytics/runs/m2h")
Z = Path("/freqtrade/backtest_results/m2h/m2h")
GATE_PAIRS = ["1INCH", "AAVE", "ATOM", "AVAX", "BNB", "DASH", "DOT", "EGLD", "ENJ", "HBAR", "IOTA", "LINK", "NEAR", "OP", "SOL", "XLM",
              "BAND", "ETH", "LTC", "XMR"]
D = ["LTC", "IOTA", "ADA", "XLM", "TRX", "DOT"]


def main() -> None:
    C = pd.read_csv(ROOT / "portfolio/p2_candidates.csv")
    idx = pd.date_range("2021-01-01", "2026-09-01", freq="D", tz="UTC")
    pnl, opens, dd = {}, {}, {}
    for _, r in C[C.role == "champ"].iterrows():
        t = load_pair(Z, r["cfg"])
        if t.empty:
            continue
        pnl[r["pair"]] = daily_pnl(t, idx); opens[r["pair"]] = open_count(t, idx)
    t = load_pair(Z, "v2b_dash_prev"); pnl["DASHb"] = daily_pnl(t, idx); opens["DASHb"] = open_count(t, idx)
    pnl, opens = pd.DataFrame(pnl), pd.DataFrame(opens)
    for p in pnl.columns:
        dd[p] = max_dd(pnl[p][pnl[p].index.year.isin(IS_YEARS)].cumsum())
    # ── полный перебор шестёрок из 20 пар с гейтом ──
    yrs = pnl.index.year.to_numpy()
    is_m = np.isin(yrs, IS_YEARS)
    X = pnl[GATE_PAIRS].to_numpy(float)
    y26 = X[yrs == 2026].sum(axis=0)
    rows = []
    for combo in itertools.combinations(range(len(GATE_PAIRS)), 6):
        p = X[:, combo].sum(axis=1)
        pis = p[is_m]
        pf_y = []
        for y in IS_YEARS:
            v = p[yrs == y]; pos, neg = v[v > 0].sum(), -v[v < 0].sum()
            pf_y.append(pos / neg if neg > 0 else np.inf)
        eq = np.cumsum(pis); ddv = float((np.maximum.accumulate(eq) - eq).max())
        s = float(pis.sum())
        rows.append((combo, s, min(pf_y), ddv, s / 4 / ddv if ddv > 0 else np.nan, float(y26[list(combo)].sum())))
    R = pd.DataFrame(rows, columns=["combo", "Σ IS", "мин PF", "maxDD", "Кальмар", "2026"])
    R["состав"] = R["combo"].map(lambda c: "+".join(GATE_PAIRS[i] for i in c))
    R["DASH"] = R["состав"].str.contains("DASH")
    pd.set_option("display.width", 300); pd.set_option("display.max_colwidth", 120)
    cols = ["состав", "Σ IS", "мин PF", "maxDD", "Кальмар", "2026", "DASH"]
    print(f"перебор шестёрок из 20 пар с гейтом: {len(R)} наборов; с DASH: {int(R.DASH.sum())}")
    print("\n=== (a) топ-5 по Кальмару ===");                       print(R.sort_values("Кальмар", ascending=False).head(5)[cols].round(2).to_string(index=False))
    print("\n=== (b) топ-5 по минимальному годовому PF ===");        print(R.sort_values("мин PF", ascending=False).head(5)[cols].round(2).to_string(index=False))
    print("\n=== (c) топ-5 по Σ IS при мин PF ≥ 1.5 ===");            print(R[R["мин PF"] >= 1.5].sort_values("Σ IS", ascending=False).head(5)[cols].round(2).to_string(index=False))
    print("\n=== (d) топ-5 по Кальмару среди наборов с DASH ===");   print(R[R.DASH].sort_values("Кальмар", ascending=False).head(5)[cols].round(2).to_string(index=False))
    print("\n=== (e) топ-5 по мин PF среди наборов с 2026 > 0 (2026 — год вне отбора; это справка, не отбор) ===")
    print(R[R["2026"] > 0].sort_values("мин PF", ascending=False).head(5)[cols].round(2).to_string(index=False))
    # ── DASH в узком наборе ──
    print("\n=== D и его варианты с DASH (равные стейки / риск-паритет) ===")
    out = []
    for lab, ms in (("D", D), ("D + DASH champ (wa)", D + ["DASH"]), ("D + DASH base", D + ["DASHb"]), ("D − ADA + DASH base", [p for p in D if p != "ADA"] + ["DASHb"]),
                    ("D − TRX − ADA + DASH base + SOL", [p for p in D if p not in ("TRX", "ADA")] + ["DASHb", "SOL"])):
        for wl in ("равные", "RP"):
            w = None
            if wl == "RP":
                inv = {m: 1 / max(dd[m], 1) for m in ms}; mean = np.mean(list(inv.values())); w = {m: v / mean for m, v in inv.items()}
            r = metrics(pnl, opens, ms, w, dd); r["набор"] = f"{lab} [{wl}]"; out.append(r)
    O = pd.DataFrame(out)
    print(O[["набор", "K", "Σ IS", "2023", "2026", "PF по годам", "PF мин IS", "maxDD IS", "Кальмар", "DD/ΣDD", "ρ день"]].to_string(index=False))
    # ── жадный по мин PF (K до 8) среди всех champ ──
    pool = [p for p in pnl.columns if p != "DASHb"]
    best = max(pool, key=lambda p: metrics(pnl, opens, [p], None, dd)["PF мин IS"]); chosen = [best]
    print("\n=== жадный по минимальному годовому PF (старт с лучшей пары, K до 8) ===")
    while len(chosen) < 8:
        cand = [(p, metrics(pnl, opens, chosen + [p], None, dd)) for p in pool if p not in chosen]
        p, m = max(cand, key=lambda x: (x[1]["PF мин IS"], x[1]["Кальмар"]))
        chosen.append(p)
        print(f"  K={len(chosen)}: +{p:6s} → мин PF {m['PF мин IS']:.2f} · Σ IS {m['Σ IS']} · maxDD {m['maxDD IS']} · Кальмар {m['Кальмар']} · 2026 {m['2026']} · {'+'.join(chosen)}")
    # ── жадный Кальмар с RP-весами на каждом шаге ──
    print("\n=== жадный Кальмар с риск-паритетом на каждом шаге (PF ≥ 1.15 каждый год) ===")
    def mrp(ms):
        inv = {m: 1 / max(dd[m], 1) for m in ms}; mean = np.mean(list(inv.values())); w = {m: v / mean for m, v in inv.items()}
        return metrics(pnl, opens, ms, w, dd)
    chosen = [max(pool, key=lambda p: metrics(pnl, opens, [p], None, dd)["Кальмар"] or -1)]
    while len(chosen) < 10:
        cand = [(p, mrp(chosen + [p])) for p in pool if p not in chosen]
        cand = [(p, m) for p, m in cand if m["PF мин IS"] >= 1.15]
        if not cand:
            break
        p, m = max(cand, key=lambda x: x[1]["Кальмар"])
        if m["Кальмар"] <= mrp(chosen)["Кальмар"]:
            break
        chosen.append(p)
        print(f"  K={len(chosen)}: +{p:6s} → Кальмар {m['Кальмар']} · мин PF {m['PF мин IS']:.2f} · Σ IS {m['Σ IS']} · maxDD {m['maxDD IS']} · 2026 {m['2026']} · {'+'.join(chosen)}")
    R.drop(columns=["combo"]).to_csv(ROOT / "portfolio/p3_sixes.csv", index=False)


if __name__ == "__main__":
    main()
