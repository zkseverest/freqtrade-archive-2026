"""
Антифит-АННОТАЦИИ на one-карте (журнал MACross_2h_Research §8; ночной мандат 0.00 п.2).

Отличие от `_m2h_antifit.py` (§6): сетка версий = (cross, sl, tp, hb) с горизонтом в СВЕЧАХ
hb {12, 24, 48, 96}; вход — one-карта (`one_map_by_year.csv` + `one_map_best.csv` trade-13);
результат — АННОТАЦИЯ рядом с версией (skip-1, перестановочный p90/p95), НЕ фильтр:
пары с Σusdt IS > 0 идут на стенд независимо от аннотаций.

ЗАПУСК (только VPS-2)
  python3 analytics/runs/_m2h_antifit_one.py --one-dir analytics/runs/m2h/one_map \
      --out runs/m2h/antifit_one
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

IS_YEARS: tuple[int, ...] = (2022, 2023, 2024, 2025)
CROSS_ORDER: list[str] = ["e5/20", "e8/34", "e10/50", "e20/100"]
HB_ORDER: list[int] = [12, 24, 48, 96]
N_PERM: int = 200
SEED: int = 42


def sum_is(df: pd.DataFrame) -> pd.DataFrame:
    """ΣR IS (2022–2025) по каждой версии (pair, cross, sl, tp, hb)."""
    d = df[df["year"].isin(IS_YEARS)]
    return (d.groupby(["pair", "cross", "sl", "tp", "hb"], as_index=False)["sumR"]
            .sum().rename(columns={"sumR": "sumR_IS"}))


def skip1_row(grid_is: pd.DataFrame, v: pd.Series) -> dict:
    """Skip-1 одной best-версии: N_b (барьеры), N_c (крест), N_g (горизонт, инф.)."""
    sl_vals = sorted(grid_is["sl"].unique())
    tp_vals = sorted(grid_is["tp"].unique())
    i_sl, i_tp = sl_vals.index(v["sl"]), tp_vals.index(v["tp"])
    sl_nb = {sl_vals[i] for i in range(max(0, i_sl - 1), min(len(sl_vals), i_sl + 2))}
    tp_nb = {tp_vals[i] for i in range(max(0, i_tp - 1), min(len(tp_vals), i_tp + 2))}

    g = grid_is[grid_is["pair"] == v["pair"]]
    nb = g[(g["cross"] == v["cross"]) & (g["hb"] == v["hb"])
           & g["sl"].isin(sl_nb) & g["tp"].isin(tp_nb)
           & ~((g["sl"] == v["sl"]) & (g["tp"] == v["tp"]))]
    ci = CROSS_ORDER.index(v["cross"])
    cross_nb = [CROSS_ORDER[i] for i in (ci - 1, ci + 1) if 0 <= i < len(CROSS_ORDER)]
    nc = g[g["cross"].isin(cross_nb) & (g["sl"] == v["sl"]) & (g["tp"] == v["tp"])
           & (g["hb"] == v["hb"])]
    hi = HB_ORDER.index(int(v["hb"]))
    hb_nb = [HB_ORDER[i] for i in (hi - 1, hi + 1) if 0 <= i < len(HB_ORDER)]
    ng = g[(g["cross"] == v["cross"]) & (g["sl"] == v["sl"]) & (g["tp"] == v["tp"])
           & g["hb"].isin(hb_nb)]
    own = g[(g["cross"] == v["cross"]) & (g["sl"] == v["sl"]) & (g["tp"] == v["tp"])
            & (g["hb"] == v["hb"])]["sumR_IS"]
    own_val = float(own.iloc[0]) if len(own) else float("nan")

    med_nb = float(nb["sumR_IS"].median()) if len(nb) else float("nan")
    share_pos = float((nb["sumR_IS"] > 0).mean()) if len(nb) else float("nan")
    nc_vals = nc["sumR_IS"].tolist()
    fail = (not len(nb)) or med_nb <= 0 or share_pos < 0.5 or (len(nc_vals) > 0
            and all(x <= 0 for x in nc_vals))
    return {"pair": v["pair"], "sumR_IS_best": own_val, "n_nb": len(nb),
            "med_nb": med_nb, "share_nb_pos": share_pos,
            "nc_vals": ";".join(f"{x:.1f}" for x in nc_vals),
            "ng_vals": ";".join(f"{x:.1f}" for x in ng["sumR_IS"]),
            "skip1": "FAIL" if fail else "PASS"}


def perm_test(df: pd.DataFrame) -> pd.DataFrame:
    """Перестановочный тест §8: max ΣR_IS пары против нулевой модели (200 перестановок, p90/p95)."""
    d = df[df["year"].isin(IS_YEARS)].copy()
    d["variant"] = (d["cross"] + "|" + d["sl"].astype(str) + "|" + d["tp"].astype(str)
                    + "|hb" + d["hb"].astype(int).astype(str))
    mat = d.pivot_table(index=["variant", "year"], columns="pair", values="sumR",
                        aggfunc="first")
    variants = mat.index.get_level_values("variant").to_numpy()
    arr = mat.to_numpy()
    n_cells, n_pairs = arr.shape

    def max_sum_is(a: np.ndarray) -> np.ndarray:
        """ΣR_IS по (variant, pair) → max по вариантам для каждой пары."""
        s = pd.DataFrame(a, columns=mat.columns)
        s["variant"] = variants
        agg = s.groupby("variant").sum(min_count=1)
        return agg.max(axis=0).to_numpy()

    t_fact = max_sum_is(arr)
    rng = np.random.default_rng(SEED)
    t_null = np.empty((N_PERM, n_pairs))
    for k in range(N_PERM):
        p = arr.copy()
        for i in range(n_cells):
            row = p[i]
            idx = np.where(~np.isnan(row))[0]
            row[idx] = row[rng.permutation(idx)]
        t_null[k] = max_sum_is(p)
    p95 = np.nanpercentile(t_null, 95, axis=0)
    p90 = np.nanpercentile(t_null, 90, axis=0)
    pval = np.nanmean(t_null >= t_fact[None, :], axis=0)
    return pd.DataFrame({"pair": mat.columns, "T_fact": t_fact, "p90_null": p90,
                         "p95_null": p95, "p_value": pval,
                         "perm_p90": np.where(t_fact > p90, "PASS", "FAIL")})


def main() -> None:
    ap = argparse.ArgumentParser(description="Антифит-аннотации на one-карте (§8 журнала)")
    ap.add_argument("--one-dir", default="analytics/runs/m2h/one_map")
    ap.add_argument("--out", default="runs/m2h/antifit_one")
    args = ap.parse_args()

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    grid = pd.read_csv(Path(args.one_dir) / "one_map_by_year.csv")
    best = pd.read_csv(Path(args.one_dir) / "one_map_best.csv")
    grid_is = sum_is(grid)

    sk = pd.DataFrame([skip1_row(grid_is, v) for _, v in best.iterrows()])
    pm = perm_test(grid)
    res = best.merge(sk, on="pair").merge(pm, on="pair")
    res["stand"] = np.where(res["usdt_is"] > 0, "STAND", "skip")
    res = res.sort_values("usdt_is", ascending=False)
    res.to_csv(out / "antifit_one_32pairs.csv", index=False)

    cols = ["pair", "cross", "sl", "tp", "hb", "n_per_year", "n_min", "usdt_is",
            "pf_usdt_min", "pf_usdt_med", "usdt_2021", "usdt_2026", "sumR_IS_best",
            "med_nb", "share_nb_pos", "skip1", "T_fact", "p90_null", "p_value",
            "perm_p90", "stand"]
    with pd.option_context("display.width", 250, "display.max_columns", 30,
                           "display.max_rows", 40):
        print(res[cols].to_string(index=False))
    print(f"\nна стенд (Σusdt IS > 0): {int((res['stand'] == 'STAND').sum())} из {len(res)}; "
          f"аннотации: skip-1 PASS {int((res['skip1'] == 'PASS').sum())}, "
          f"перестановочный p90 PASS {int((res['perm_p90'] == 'PASS').sum())} "
          f"(ожидание нулевой модели ~{0.1 * len(res):.0f} из {len(res)})")


if __name__ == "__main__":
    main()
