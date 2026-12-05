#!/usr/bin/env python3
"""MACross-2H — ПОРТФЕЛЬНАЯ ОСЬ v2 (решение пользователя 15.09.2026: «доработай ветку с вице-чемпионами и портфелем,
смоделируй портфели и эквити, посчитай метрики так, чтобы пары давали синергию, нивелировали просадки»).

Кандидаты (только линейки БЕЗ ML — они считались на корректном стенде, v2l1/v2l2 + базы v2b):
  на пару: `champ` — линейка с гейтом 1.15 и максимальным мин PF (если гейта нет — максимум Σ IS),
           `vice`  — линейка с максимальной Σ IS (если отличается от champ), `base` — база-чемпион v2.
Сделки — zip стенда по годам 2021–2026 (стейк 100 × 3, одна позиция на пару, слоты независимы).
Портфель = сумма дневных PnL пар с весами (вес = множитель стейка пары).

Наборы:
  A  champ всех пар с гейтом хотя бы у одной линейки (20 пар);        B  champ всех 32 пар;
  C  vice всех 32 пар;                                                D  greedy-Кальмар: с ограничением PF ≥ 1.15
     в КАЖДОМ IS-году портфеля, старт с лучшей пары по Кальмару, добавляем пару, максимально повышающую Кальмар набора;
  E  greedy-min-corr K = 5 / 8 / 12 (как в `_m2h_portfolio.py`);       F  «страховка 2023»: пары с 2023 > 0 (champ);
  RP жадный набор D с весами риск-паритета (стейк пары ∝ 1 / maxDD IS пары, среднее = 1).
Метрики набора: Σ по годам и PF по годам (мин), maxDD IS, Кальмар (Σ IS/год ÷ maxDD IS), коэффициент диверсификации
maxDD набора ÷ Σ maxDD пар (чем меньше, тем сильнее просадки гасят друг друга), средняя попарная корреляция (день /
месяц), худший месяц, максимум одновременно открытых. Нулевая модель — случайные недельные сдвиги рядов (500).
Эквити наборов → PNG. Запуск в docker (VPS-2):
  python3 /freqtrade/analytics/runs/_m2h_portfolio2.py [--extra ZEC=z15_sl14i_S35_s42]
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, "/freqtrade/analytics/runs")
from _m2h_portfolio import IS_YEARS, YEARS, daily_pnl, load_pair, max_dd, null_model, open_count, pf  # noqa: E402

ROOT = Path("/freqtrade/analytics/runs/m2h")
GATE = 1.15


def candidates() -> pd.DataFrame:
    """Таблица кандидатов: pair, role (champ/vice/base), cfg, usdt_is, pf_min, gate."""
    rows = []
    for pf_, ef in (("v2_lines/v2l1_pairs.csv", "v2_lines/v2l1_eval.csv"), ("v2_lines_ext/v2l2_pairs.csv", "v2_lines_ext/v2l2_eval.csv")):
        P, E = pd.read_csv(ROOT / pf_), pd.read_csv(ROOT / ef)
        ch = pd.concat([pd.read_csv(ROOT / "v2_lines/v2_champions.csv"), pd.read_csv(ROOT / "v2_lines_ext/v2_champions.csv")])
        base_cfg = dict(zip(ch["pair"], ch["champion"]))
        for _, r in P.iterrows():
            pair = r["pair"]; sub = E[E.pair == pair]
            g = sub[sub.gate == True]  # noqa: E712
            champ = g.sort_values("pf_min", ascending=False).iloc[0] if len(g) else sub.sort_values("usdt_is", ascending=False).iloc[0]
            vice = sub.sort_values("usdt_is", ascending=False).iloc[0]
            b = re.search(r"Σ(\d+) PF([\d.]+)", str(r["base"]))
            rows.append(dict(pair=pair, role="champ", cfg=champ["cfg"], usdt_is=float(champ["usdt_is"]), pf_min=float(champ["pf_min"]), gate=bool(champ["gate"]), pair_gate=int(r["n_gate"]) > 0))
            rows.append(dict(pair=pair, role="vice", cfg=vice["cfg"], usdt_is=float(vice["usdt_is"]), pf_min=float(vice["pf_min"]), gate=bool(vice["gate"]), pair_gate=int(r["n_gate"]) > 0))
            rows.append(dict(pair=pair, role="base", cfg=base_cfg.get(pair, ""), usdt_is=float(b.group(1)) if b else np.nan, pf_min=float(b.group(2)) if b else np.nan, gate=bool(r["base_gate"]), pair_gate=int(r["n_gate"]) > 0))
    return pd.DataFrame(rows)


def metrics(pnl: pd.DataFrame, opens: pd.DataFrame, members: list[str], w: dict[str, float] | None = None, dd_pairs: dict[str, float] | None = None) -> dict:
    w = w or {m: 1.0 for m in members}
    p = sum(pnl[m] * w[m] for m in members)
    is_m = p.index.year.isin(IS_YEARS)
    p_is = p[is_m]
    by_year = {y: float(p[p.index.year == y].sum()) for y in YEARS}
    pf_year = {y: pf(p[p.index.year == y].to_numpy(float)) for y in IS_YEARS}
    dd_is = max_dd(p_is.cumsum())
    monthly = p.resample("ME").sum()
    corr_d = pnl[members].corr(); corr_m = pnl[members].resample("ME").sum().corr()
    off = lambda c: float(c.where(~np.eye(len(members), dtype=bool)).stack().mean()) if len(members) > 1 else np.nan  # noqa: E731
    conc = opens[members].sum(axis=1)
    sum_dd = sum((dd_pairs or {}).get(m, np.nan) * w[m] for m in members) if dd_pairs else np.nan
    return {"K": len(members), "Σ IS": round(float(p_is.sum())), **{f"{y}": round(v) for y, v in by_year.items()},
            "PF мин IS": round(min(pf_year.values()), 2), "PF по годам": "/".join(f"{pf_year[y]:.2f}" for y in IS_YEARS),
            "лет≥1.15": int(sum(v >= GATE for v in pf_year.values())),
            "maxDD IS": round(dd_is), "Кальмар": round(float(p_is.sum()) / 4 / dd_is, 2) if dd_is > 0 else np.nan,
            "DD/ΣDD": round(dd_is / sum_dd, 2) if sum_dd and np.isfinite(sum_dd) and sum_dd > 0 else np.nan,
            "ρ день": round(off(corr_d), 3), "ρ месяц": round(off(corr_m), 3), "худш. мес": round(float(monthly.min())),
            "макс откр.": int(conc.max()), "состав": "+".join(members)}


def greedy_calmar(pnl: pd.DataFrame, opens: pd.DataFrame, pool: list[str], dd_pairs: dict[str, float], w: dict[str, float] | None = None, k_max: int = 16) -> list[str]:
    """Прямой жадный отбор по Кальмару с ограничением PF ≥ 1.15 в каждом IS-году набора."""
    def ok(ms: list[str]) -> tuple[bool, float]:
        m = metrics(pnl, opens, ms, w, dd_pairs)
        return m["PF мин IS"] >= GATE, (m["Кальмар"] if np.isfinite(m["Кальмар"]) else -1)
    singles = [(p, *ok([p])) for p in pool]
    start = [s for s in singles if s[1]] or singles
    chosen = [max(start, key=lambda s: s[2])[0]]
    while len(chosen) < k_max:
        best = None
        for p in pool:
            if p in chosen:
                continue
            good, cal = ok(chosen + [p])
            if good and (best is None or cal > best[1]):
                best = (p, cal)
        cur = ok(chosen)[1]
        if best is None or best[1] <= cur:
            break
        chosen.append(best[0])
    return chosen


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--zips", default="/freqtrade/backtest_results/m2h/m2h")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/portfolio")
    ap.add_argument("--extra", nargs="*", default=[], help="доп. кандидаты pair=cfg (роль extra)")
    ap.add_argument("--seed", type=int, default=42)
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(a.seed)
    C = candidates()
    for e in a.extra:
        pr, cfg = e.split("=")
        C = pd.concat([C, pd.DataFrame([dict(pair=pr.upper(), role="extra", cfg=cfg, usdt_is=np.nan, pf_min=np.nan, gate=False, pair_gate=False)])], ignore_index=True)
    C = C[C.cfg.astype(str) != ""].drop_duplicates(["pair", "cfg"]).reset_index(drop=True)
    C.to_csv(out / "p2_candidates.csv", index=False)
    idx = pd.date_range("2021-01-01", "2026-09-01", freq="D", tz="UTC")
    pnl, opens, dd_pairs, keys = {}, {}, {}, {}
    for _, r in C.iterrows():
        t = load_pair(Path(a.zips), r["cfg"])
        if t.empty:
            continue
        key = f"{r['pair']}:{r['role']}"
        keys[key] = r["cfg"]
        pnl[key] = daily_pnl(t, idx); opens[key] = open_count(t, idx)
        dd_pairs[key] = max_dd(pnl[key][pnl[key].index.year.isin(IS_YEARS)].cumsum())
    pnl, opens = pd.DataFrame(pnl), pd.DataFrame(opens)
    print(f"кандидатов с сделками: {len(pnl.columns)} (пар {C.pair.nunique()})")

    # одиночные метрики кандидатов
    single = pd.DataFrame([{**{"кандидат": k, "cfg": keys[k]}, **metrics(pnl, opens, [k], None, dd_pairs)} for k in pnl.columns])
    single.to_csv(out / "p2_singles.csv", index=False)

    champ = [k for k in pnl.columns if k.endswith(":champ")]
    vice = [k for k in pnl.columns if k.endswith(":vice")]
    gate_pairs = set(C[C.pair_gate].pair)
    A = [k for k in champ if k.split(":")[0] in gate_pairs]
    F = [k for k in champ if float(pnl[k][pnl[k].index.year == 2023].sum()) > 0]
    rows = []
    rows.append({"набор": "A champ пар с гейтом", **metrics(pnl, opens, A, None, dd_pairs)})
    rows.append({"набор": "B champ всех пар", **metrics(pnl, opens, champ, None, dd_pairs)})
    rows.append({"набор": "C vice всех пар", **metrics(pnl, opens, vice, None, dd_pairs)})
    rows.append({"набор": "F champ с 2023 > 0", **metrics(pnl, opens, F, None, dd_pairs)})
    D = greedy_calmar(pnl, opens, champ, dd_pairs)
    rows.append({"набор": "D greedy-Кальмар (PF≥1.15 каждый год)", **metrics(pnl, opens, D, None, dd_pairs)})
    Dv = greedy_calmar(pnl, opens, champ + vice, dd_pairs)
    rows.append({"набор": "D′ greedy-Кальмар из champ+vice", **metrics(pnl, opens, Dv, None, dd_pairs)})
    corr_d = pnl[champ].corr()
    from _m2h_portfolio import greedy_min_corr
    for k in (5, 8, 12):
        rows.append({"набор": f"E min-corr K={k}", **metrics(pnl, opens, greedy_min_corr(corr_d, k), None, dd_pairs)})
    # риск-паритет на D и на B
    for lab, ms in (("RP на D", D), ("RP на B", champ)):
        inv = {m: 1.0 / max(dd_pairs[m], 1.0) for m in ms}
        mean = np.mean(list(inv.values())); w = {m: v / mean for m, v in inv.items()}
        r = metrics(pnl, opens, ms, w, dd_pairs); r["состав"] = "веса " + ", ".join(f"{m.split(':')[0]}×{w[m]:.2f}" for m in ms)
        rows.append({"набор": lab, **r})
    ex = [k for k in pnl.columns if k.endswith(":extra")]
    if ex:
        rows.append({"набор": "D + extra (ZEC трек)", **metrics(pnl, opens, D + ex, None, dd_pairs)})
    R = pd.DataFrame(rows)
    R.to_csv(out / "p2_sets.csv", index=False)
    pd.set_option("display.width", 320); pd.set_option("display.max_colwidth", 400)
    print("\n=== кандидаты (одиночные): Σ IS / PF по годам / maxDD IS ===")
    print(single[["кандидат", "Σ IS", "PF по годам", "PF мин IS", "maxDD IS", "Кальмар", "2023", "2026"]].sort_values("Кальмар", ascending=False).to_string(index=False))
    print("\n=== наборы ===")
    print(R.drop(columns=["состав"]).to_string(index=False))
    print("\nсоставы:")
    for _, r in R.iterrows():
        print(f"  {r['набор']}: {r['состав']}")
    # вклад пары в набор D: ΔmaxDD и ΔКальмар при исключении
    base = metrics(pnl, opens, D, None, dd_pairs)
    contrib = []
    for m in D:
        rest = [x for x in D if x != m]
        mm = metrics(pnl, opens, rest, None, dd_pairs)
        contrib.append({"пара": m, "Σ IS пары": round(float(pnl[m][pnl[m].index.year.isin(IS_YEARS)].sum())), "2023 пары": round(float(pnl[m][pnl[m].index.year == 2023].sum())),
                        "ΔmaxDD без неё": mm["maxDD IS"] - base["maxDD IS"], "ΔКальмар без неё": round(mm["Кальмар"] - base["Кальмар"], 2), "ρ с остальными": round(float(corr_d[m].reindex(rest).mean()), 3) if rest else np.nan})
    print("\n=== вклад пар в набор D (ΔmaxDD при исключении: отрицательное = пара увеличивает просадку набора) ===")
    print(pd.DataFrame(contrib).sort_values("ΔКальмар без неё").to_string(index=False))
    # нулевая модель для D и A
    for lab, ms in (("D", D), ("A", A)):
        corrs, dds = null_model(pnl, ms, rng)
        m = metrics(pnl, opens, ms, None, dd_pairs)
        print(f"нулевая модель {lab} (500 недельных сдвигов): maxDD IS факт {m['maxDD IS']} против p50 {np.median(dds):.0f} / p05 {np.quantile(dds, 0.05):.0f}; "
              f"p(DD ≤ факта) = {(dds <= m['maxDD IS']).mean():.3f}; ρ факт {m['ρ день']} против p50 {np.median(corrs):.3f}")
    # эквити
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(13, 6))
        for lab, ms in (("A champ с гейтом", A), ("B champ все", champ), ("D greedy-Кальмар", D), ("F 2023>0", F)):
            eq = sum(pnl[m] for m in ms).cumsum()
            ax.plot(eq.index, eq.values, label=f"{lab} (K={len(ms)})")
        for y in (2022, 2023, 2024, 2025, 2026):
            ax.axvline(pd.Timestamp(f"{y}-01-01", tz="UTC"), color="grey", lw=0.5, ls="--")
        ax.set_title("MACross-2H: эквити портфелей (стейк 100 × 3 на пару, одна позиция на пару)")
        ax.set_ylabel("USDT"); ax.legend(); ax.grid(alpha=0.3)
        fig.tight_layout(); fig.savefig(out / "portfolio2_equity.png", dpi=110)
        print(f"PNG: {out / 'portfolio2_equity.png'}")
    except Exception as e:  # noqa: BLE001
        print(f"PNG не построен: {e}")
    print(f"CSV: {out}")


if __name__ == "__main__":
    main()
