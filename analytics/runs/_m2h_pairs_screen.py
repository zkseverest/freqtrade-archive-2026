#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs — компактный скрин батча фазы 3 для записи в журнал (директор, 28.09.2026).

1) счётчики на сиде 42 по паре × каркасу (ch|fa из имени `pp3b_<пара>_<каркас>_…`): К1-скрин (PF ≥ 1.15 в каждом году 2022–2025),
   К2-скрин (×база ≥ 2, PF мин ≥ PF мин базы, PF 2026 ≥ 1.0), К3-скрин (плацебо ≥ 95), пересечения и подусловия;
2) лучший по рангу оценщика конфиг пары × каркаса;
3) превью отбора следующих фаз: ранг формулы ZEC по объединению оценок (`_m2h_pairs_gen.ranked`) — топ-N на пару.

Запуск (docker VPS-2, PYTHONPATH=/freqtrade/analytics/runs):
  python _m2h_pairs_screen.py --eval p3/pp3b_eval.csv --union p3/pp3_eval.csv,p3/pp3x_eval.csv,p3/pp3b_eval.csv --top 2,10
"""
from __future__ import annotations

import argparse

import pandas as pd

from _m2h_pairs_gen import OUT, ranked

IS = ("2022", "2023", "2024", "2025")


def frame_of_cfg(cfg: str) -> str:
    """Каркас из имени конфига (`pp3b_<пара>_<ch|fa>_…`, `pp3c_pp3b_<пара>_<ch|fa>_…`); для соло-батчей — по имени батча."""
    parts = cfg.split("_")
    for t in parts[1:4]:
        if t in ("ch", "fa"):
            return t
    return {"pp3": "p3", "pp3x": "other"}.get(parts[0], "?")


def vs_source(E: pd.DataFrame, evals: list[str]) -> None:
    """pp3c: вариант F/G против своего источника (`pp3c_<источник>_<тег>`): Δ Σ IS, Δ дохода, PF мин, плацебо, N в год."""
    U = pd.concat([pd.read_csv(OUT / e) for e in evals if (OUT / e).exists()], ignore_index=True).drop_duplicates("cfg")
    U = U[U["status"] == "ok"].set_index("cfg")
    E = E.copy()
    E["src"] = E["cfg"].str.replace(r"^pp3c_", "", regex=True).str.rsplit("_", n=1).str[0]
    E["tag"] = E["cfg"].str.rsplit("_", n=1).str[1]
    print("\nВариант против источника (источник: Σ IS / доход % / PF мин / плацебо / N в год → вариант: те же, Δ дохода п.п.; статус не ok — отметка):")
    for src, g in E.groupby("src", sort=False):
        if src not in U.index:
            continue
        s = U.loc[src]
        print(f"{src}: {s.S_IS:.0f} / {s.ret_IS:.2f} / {s.PF_min:.2f} / {s.placebo_pct:.1f} / {s.N_yr:.0f}")
        for _, r in g.iterrows():
            if r["status"] != "ok":
                print(f"   {r['tag']:6s} — {r['status']}")
                continue
            print(f"   {r['tag']:6s} {r['S_IS']:7.0f} / {r['ret_IS']:5.2f} / {r['PF_min']:4.2f} / {r['placebo_pct']:5.1f} / {r['N_yr']:4.0f}"
                  f"  Δдох {r['ret_IS'] - s['ret_IS']:+.2f}  ΔPFmin {r['PF_min'] - s['PF_min']:+.2f}  | "
                  + " | ".join(str(r[y]) for y in (*IS, "2026")))
    by_tag = E[E["status"] == "ok"].assign(d=lambda d: d["ret_IS"] - d["src"].map(U["ret_IS"]),
                                           dp=lambda d: d["PF_min"] - d["src"].map(U["PF_min"]))
    print("\nПо вариантам (12 источников): число источников с Δ дохода > 0 / медиана Δ дохода п.п. / медиана Δ PF мин:")
    for t, g in by_tag.groupby("tag", sort=False):
        print(f"   {t:6s} {int((g['d'] > 0).sum())}/{len(g)}  {g['d'].median():+.2f}  {g['dp'].median():+.2f}")


def screen(E: pd.DataFrame) -> None:
    """Счётчики и лучший по рангу на паре × каркасе."""
    E = E[E["status"] == "ok"].copy()
    E["frame"] = E["cfg"].map(frame_of_cfg)
    k1 = pd.concat([E[f"PF{y}"] >= 1.15 for y in IS], axis=1).all(axis=1)
    xb, pfm, p26 = E["x_base"] >= 2.0, E["PF_min"] >= E["base_PF_min"], E["PF2026"] >= 1.0
    k2, k3 = xb & pfm & p26, E["placebo_pct"].fillna(0) >= 95
    E = E.assign(K1=k1, K2=k2, K3=k3, xb=xb, pfm=pfm, p26=p26)
    print("пара каркас N | К1 К2 К3 К1∧К3 К2∧К3 | ×б≥2 PFмин≥б PF26≥1 ×б∧PFмин | макс ×база (cfg) | макс PF мин (cfg) | мед ×база D/E | плацебо мед")
    for (p, fr), g in E.groupby(["pair", "frame"], sort=True):
        mx, mp = g.loc[g["x_base"].idxmax()], g.loc[g["PF_min"].idxmax()]
        med = "/".join(f"{g.loc[g['block'] == b, 'x_base'].median():.2f}" for b in ("D", "E"))
        print(f"{p} {fr} {len(g)} | {g.K1.sum()} {g.K2.sum()} {g.K3.sum()} {(g.K1 & g.K3).sum()} {(g.K2 & g.K3).sum()} | "
              f"{g.xb.sum()} {g.pfm.sum()} {g.p26.sum()} {(g.xb & g.pfm).sum()} | {mx.x_base:.2f} ({mx.cfg}) | "
              f"{mp.PF_min:.2f} ({mp.cfg}) | {med} | {g['placebo_pct'].median():.1f}")
    print(f"ИТОГО: К1 {E.K1.sum()} · К2 {E.K2.sum()} · К3 {E.K3.sum()} · К1∧К3 {(E.K1 & E.K3).sum()} · К2∧К3 {(E.K2 & E.K3).sum()} из {len(E)}")
    for nm in ("K1", "K2"):
        s = E[E[nm]]
        if len(s):
            print(f"{nm}: " + "; ".join(f"{r.cfg} (плацебо {r.placebo_pct:.1f}, К2 {'✓' if r.K2 else '✗'}, К3 {'✓' if r.K3 else '✗'})"
                                        for r in s.itertuples()))
    print("\nЛучший по рангу (Σ IS / доход % / ×база / PF мин / N в год / плацебо; 2022 | 2023 | 2024 | 2025 | 2026):")
    for (p, fr), g in E.groupby(["pair", "frame"], sort=True):
        r = g.sort_values("rank", ascending=False).iloc[0]
        print(f"- {p} {fr} `{r.cfg}` ({r.block}): {r.S_IS:.0f} / {r.ret_IS:.2f} / {r.x_base:.2f} / {r.PF_min:.2f} / {r.N_yr:.0f} / "
              f"{r.placebo_pct:.1f}; " + " | ".join(str(r[y]) for y in (*IS, "2026")))


def union(evals: list[str], tops: list[int]) -> None:
    """Превью: топ-N по рангу формулы ZEC на объединении оценок (тот же `ranked`, что у генератора p3c/p3d)."""
    E = pd.concat([pd.read_csv(OUT / e) for e in evals if (OUT / e).exists()], ignore_index=True)
    n = max(tops)
    print(f"\nОбъединение {', '.join(evals)} — топ-{n} на пару по рангу (rank_u; Σ IS / доход % / ×база / PF мин / PF ср / N в год / плацебо):")
    for p in sorted(E["pair"].unique()):
        R = ranked(evals, p).head(n)
        print(f"{p}:")
        for i, r in enumerate(R.itertuples(), 1):
            mark = " ←" + ",".join(f"топ-{t}" for t in tops if i <= t) if i <= min(tops) else ""
            print(f"  {i:2d}. {r.cfg} [{r.block}] {r.rank_u:.3f}: {r.S_IS:.0f} / {r.ret_IS:.2f} / {r.x_base:.2f} / {r.PF_min:.2f} / "
                  f"{r.PF_avg:.2f} / {r.N_yr:.0f} / {r.plc:.1f}{mark}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--eval", required=True, help="оценка батча относительно analytics/runs/m2h/pairs")
    ap.add_argument("--union", default="", help="оценки через запятую для превью ранга")
    ap.add_argument("--top", default="2,10")
    ap.add_argument("--vs-source", action="store_true", help="pp3c: каждый вариант против своего источника по --union")
    a = ap.parse_args()
    screen(pd.read_csv(OUT / a.eval))
    if a.vs_source and a.union:
        vs_source(pd.read_csv(OUT / a.eval), a.union.split(","))
    if a.union:
        union(a.union.split(","), [int(x) for x in a.top.split(",")])


if __name__ == "__main__":
    main()
