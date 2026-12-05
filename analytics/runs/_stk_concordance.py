"""
Тест согласованности важности признаков П1–П3 (журнал MACross_StackVsPair_SL_Research.md §3.5).

Что делает:
  1. Из `fi_<arm>_s<seed>.csv` (gain-важность на каждое окно) строит средний РАНГ каждого
     признака по окнам года и по всем окнам (pooled). Признак, не вошедший ни в одно дерево
     окна, получает гейн 0 и, соответственно, худший ранг этого окна.
  2. Между парами: Spearman, Kendall τ и взвешенный τ Кендалла (акцент на верхушке рейтинга,
     Прадо гл. 8.4.2) между векторами средних рангов каждой пары с каждой; медиана внедиагонали
     даёт ρ_sl (по 14 признакам стоп-головы) и ρ_tp (по 15 признакам тейк-головы).
  3. Внутри пары: те же корреляции между годами (2023↔2024, 2024↔2025, 2023↔2025).
  4. Рейтинг признаков ветви S (стек) — информационно.
  5. Диаграмма матриц ρ (Spearman) для sl и tp.

Выход: `<run>/fi_concordance.csv`, `<run>/fi_ranks.csv`,
       `user-data-ai/strategies/MACross_StackVsPair_SL_rho.png`

Запуск:  python3 analytics/runs/_stk_concordance.py --run analytics/runs/stk1 --seed 42
"""
from __future__ import annotations

import argparse
import itertools
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import kendalltau, spearmanr, weightedtau

RUN_DIR = Path("/home/dev/trade/analytics/runs/stk1")
PNG = Path("/home/dev/trade/user-data-ai/strategies/MACross_StackVsPair_SL_rho.png")

HEAD_N = {"sl": 14, "tp": 15}


def mean_ranks(fi: pd.DataFrame, features: list[str]) -> pd.Series:
    """
    Средний ранг признаков по окнам: в каждом окне гейн → ранг (1 = самый важный),
    отсутствующие признаки получают гейн 0. Возвращает Series ранг по признаку.
    """
    if fi.empty:
        return pd.Series(dtype=float)
    piv = fi.pivot_table(index="window_id", columns="feature", values="gain", aggfunc="sum")
    piv = piv.reindex(columns=features).fillna(0.0)
    ranks = piv.rank(axis=1, ascending=False, method="average")
    return ranks.mean(axis=0)


def _corrs(a: pd.Series, b: pd.Series) -> tuple[float, float, float]:
    """Spearman, Kendall τ и взвешенный τ между двумя векторами рангов."""
    idx = sorted(set(a.index) & set(b.index))
    x, y = a.reindex(idx).to_numpy(float), b.reindex(idx).to_numpy(float)
    if len(idx) < 4:
        return (np.nan,) * 3
    sp = float(spearmanr(x, y).correlation)
    kt = float(kendalltau(x, y).correlation)
    # взвешенный τ считается по «важности» = минус ранг (чем меньше ранг, тем выше вес)
    wt = float(weightedtau(-x, -y).correlation)
    return sp, kt, wt


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", default=str(RUN_DIR))
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--mcw", type=int, default=10)
    ap.add_argument("--png", default=str(PNG))
    args = ap.parse_args()
    run = Path(args.run)

    tag = f"_mcw{args.mcw}" if args.mcw != 10 else ""
    fi_pair = pd.read_csv(run / f"fi_pair_s{args.seed}{tag}.csv")
    stack_path = run / f"fi_stack_s{args.seed}{tag}.csv"
    fi_stack = pd.read_csv(stack_path) if stack_path.exists() else pd.DataFrame()
    for df in (fi_pair, fi_stack):
        if not df.empty:
            df["year"] = pd.DatetimeIndex(df["test_start"]).year

    rows: list[dict] = []
    rank_rows: list[dict] = []
    rho_mat: dict[str, pd.DataFrame] = {}

    for head in ("sl", "tp"):
        h = fi_pair[fi_pair["head"] == head]
        if h.empty:
            continue
        features = sorted(h["feature"].unique())
        pairs = sorted(h["pair"].unique())
        # ── средние ранги: pooled по IS-годам и по каждому году
        pooled: dict[str, pd.Series] = {}
        per_year: dict[tuple[str, int], pd.Series] = {}
        for p in pairs:
            g = h[h["pair"] == p]
            pooled[p] = mean_ranks(g[g["year"] <= 2025], features)
            for y in (2023, 2024, 2025):
                per_year[(p, y)] = mean_ranks(g[g["year"] == y], features)
        for p in pairs:
            for f in features:
                rank_rows.append({"head": head, "arm": "pair", "pair": p, "feature": f,
                                  "rank_pooled": round(float(pooled[p].get(f, np.nan)), 3),
                                  **{f"rank_{y}": round(float(per_year[(p, y)].get(f, np.nan)), 3)
                                     for y in (2023, 2024, 2025)}})
        # ── между парами
        m = pd.DataFrame(index=pairs, columns=pairs, dtype=float)
        for a, b in itertools.combinations(pairs, 2):
            sp, kt, wt = _corrs(pooled[a], pooled[b])
            rows.append({"head": head, "kind": "BETWEEN", "pair_a": a, "pair_b": b,
                         "spearman": round(sp, 4), "kendall": round(kt, 4),
                         "wkendall": round(wt, 4)})
            m.loc[a, b] = m.loc[b, a] = sp
        for p in pairs:
            m.loc[p, p] = 1.0
        rho_mat[head] = m
        # ── внутри пары по годам
        for p in pairs:
            for y1, y2 in ((2023, 2024), (2024, 2025), (2023, 2025)):
                sp, kt, wt = _corrs(per_year[(p, y1)], per_year[(p, y2)])
                rows.append({"head": head, "kind": f"WITHIN:{p}:{y1}-{y2}", "pair_a": p,
                             "pair_b": p, "spearman": round(sp, 4), "kendall": round(kt, 4),
                             "wkendall": round(wt, 4)})
        # ── рейтинг ветви S (информационно)
        if not fi_stack.empty:
            s = fi_stack[fi_stack["head"] == head]
            st = mean_ranks(s[s["year"] <= 2025], features)
            for f in features:
                rank_rows.append({"head": head, "arm": "stack", "pair": "STACK", "feature": f,
                                  "rank_pooled": round(float(st.get(f, np.nan)), 3)})
            for p in pairs:
                sp, kt, wt = _corrs(pooled[p], st)
                rows.append({"head": head, "kind": "STACK_VS_PAIR", "pair_a": "STACK",
                             "pair_b": p, "spearman": round(sp, 4), "kendall": round(kt, 4),
                             "wkendall": round(wt, 4)})

    out = pd.DataFrame(rows)
    out.to_csv(run / "fi_concordance.csv", index=False)
    pd.DataFrame(rank_rows).to_csv(run / "fi_ranks.csv", index=False)

    # ── сводка в stdout
    print("=== медианы (§3.5) ===")
    for head in ("sl", "tp"):
        b = out[(out["head"] == head) & (out["kind"] == "BETWEEN")]
        w = out[(out["head"] == head) & (out["kind"].str.startswith("WITHIN"))]
        s = out[(out["head"] == head) & (out["kind"] == "STACK_VS_PAIR")]
        if b.empty:
            continue
        print(f"{head}: между парами  Spearman {b['spearman'].median():.3f} "
              f"Kendall {b['kendall'].median():.3f} вз.τ {b['wkendall'].median():.3f} "
              f"(n пар-пар {len(b)}, размах Spearman {b['spearman'].min():.3f}…"
              f"{b['spearman'].max():.3f})")
        print(f"{head}: внутри пары по годам  Spearman {w['spearman'].median():.3f} "
              f"Kendall {w['kendall'].median():.3f} вз.τ {w['wkendall'].median():.3f}")
        if not s.empty:
            print(f"{head}: стек против пар  Spearman {s['spearman'].median():.3f}")

    # ── диаграмма
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        heads = [h for h in ("sl", "tp") if h in rho_mat]
        fig, axes = plt.subplots(1, len(heads), figsize=(6.2 * len(heads), 5.4))
        if len(heads) == 1:
            axes = [axes]
        for ax, head in zip(axes, heads):
            m = rho_mat[head].astype(float)
            im = ax.imshow(m.to_numpy(), vmin=-1, vmax=1, cmap="RdBu_r")
            ax.set_xticks(range(len(m)), m.columns, rotation=45, ha="right", fontsize=8)
            ax.set_yticks(range(len(m)), m.index, fontsize=8)
            for i in range(len(m)):
                for j in range(len(m)):
                    ax.text(j, i, f"{m.iloc[i, j]:.2f}", ha="center", va="center", fontsize=7)
            med = out[(out["head"] == head) & (out["kind"] == "BETWEEN")]["spearman"].median()
            ax.set_title(f"голова {head}: ранговая корреляция важности\n"
                         f"между парами (Spearman), медиана {med:.3f}", fontsize=10)
            fig.colorbar(im, ax=ax, shrink=0.8)
        fig.suptitle("MACross 4h — согласованность рангов важности признаков между парами "
                     f"(ветвь P, сид {args.seed}, IS 2023–2025)", fontsize=11)
        fig.tight_layout()
        fig.savefig(args.png, dpi=140)
        print(f"диаграмма: {args.png}")
    except Exception as exc:                      # noqa: BLE001
        print(f"диаграмма не построена: {exc}")

    print(f"сохранено: {run / 'fi_concordance.csv'} ({len(out)} строк), "
          f"{run / 'fi_ranks.csv'}")


if __name__ == "__main__":
    main()
