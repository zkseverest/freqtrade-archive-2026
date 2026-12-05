"""
M2 ветки MACross-2H — антифит-долг §24.2: skip-1 + перестановочный тест на карте эджа.

Пре-регистрация критериев — журнал `MACross_2h_Research.md` §6 (04.09.2026, ДО расчёта).

ЧТО СЧИТАЕТСЯ. Для каждой из 20 пар паспорта §0 (версии из `top20_2h_usdt_s100x3.csv`):
  · skip-1: соседи версии по сетке — N_b (|Δidx SL| ≤ 1 и |Δidx TP| ≤ 1, тот же крест/hd,
    сама точка исключена), N_c (соседний крест, та же точка), N_h (другой горизонт, инф.);
    FAIL, если медиана ΣR_IS(N_b) ≤ 0 ИЛИ доля N_b с ΣR_IS > 0 < 0.5 ИЛИ все N_c ≤ 0;
  · перестановочный тест (образец §17.6 StackVsPair): T_pair = max по 2h-вариантам пары
    ΣR_IS (2022–2025); нулевая модель — 200 перестановок sumR между 20 парами внутри
    ячейки (вариант × год); PASS, если T_pair > p95 нулевого распределения максимума.

ДАННЫЕ. Готовые per-year CSV карты эджа (новые прогоны не нужны): edge_sl/g1..g4 (полный
свип SL/TP × hd), edge_map_b2 (2/4, 2.5/5, 3/6 × hd), edge_map (1.5/3 h4, колонок sl/tp/hd
нет — заполняются константами). Только tf = 2h. Метрика — ΣR IS = Σ sumR за 2022–2025.

ЗАПУСК (только VPS-2)
  python3 analytics/runs/_m2h_antifit.py --edge-dir <dir с edge_sl,edge_map_b2,edge_map> \
      --ref <top20_2h_usdt_s100x3.csv> --out <выходной каталог>
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

import numpy as np
import pandas as pd

IS_YEARS: tuple[int, ...] = (2022, 2023, 2024, 2025)
CROSS_ORDER: list[str] = ["e5/20", "e8/34", "e10/50", "e20/100"]
N_PERM: int = 200
SEED: int = 42


def load_grid(edge_dir: Path) -> pd.DataFrame:
    """Объединённая 2h-сетка per-year: edge_sl/g1..g4 + edge_map_b2 + edge_map (с дедупом)."""
    frames: list[pd.DataFrame] = []
    for g in sorted((edge_dir / "edge_sl").glob("g*/edge_map_by_year.csv")):
        frames.append(pd.read_csv(g))
    b2 = edge_dir / "edge_map_b2" / "edge_map_by_year.csv"
    if b2.exists():
        frames.append(pd.read_csv(b2))
    em = edge_dir / "edge_map" / "edge_map_by_year.csv"
    if em.exists():
        df_em = pd.read_csv(em)
        if "sl" not in df_em.columns:  # старый формат: фиксированные барьеры 1.5/3.0, hd 4
            df_em["sl"], df_em["tp"], df_em["hd"] = 1.5, 3.0, 4
        frames.append(df_em)
    df = pd.concat(frames, ignore_index=True)
    df = df[df["tf"] == "2h"].copy()
    before = len(df)
    df = df.drop_duplicates(subset=["pair", "cross", "sl", "tp", "hd", "year"], keep="first")
    print(f"строк 2h: {len(df)} (дублей отброшено {before - len(df)})")
    return df


def parse_ref(ref: Path) -> pd.DataFrame:
    """Версии 20 пар из top20-CSV: combo 'e5/20 2.5/5.0 h8' → cross, sl, tp, hd."""
    top = pd.read_csv(ref)
    rows: list[dict] = []
    for _, r in top.iterrows():
        m = re.match(r"(e\d+/\d+) ([\d.]+)/([\d.]+) h(\d+)", r["combo"])
        if m is None:
            raise ValueError(f"combo не разобран: {r['combo']}")
        rows.append({"pair": r["pair"], "cross": m.group(1), "sl": float(m.group(2)),
                     "tp": float(m.group(3)), "hd": int(m.group(4))})
    return pd.DataFrame(rows)


def sum_is(df: pd.DataFrame) -> pd.DataFrame:
    """ΣR IS (2022–2025) по каждому варианту (pair, cross, sl, tp, hd)."""
    d = df[df["year"].isin(IS_YEARS)]
    return (d.groupby(["pair", "cross", "sl", "tp", "hd"], as_index=False)["sumR"]
            .sum().rename(columns={"sumR": "sumR_IS"}))


def skip1_row(grid_is: pd.DataFrame, v: pd.Series) -> dict:
    """Skip-1 одной версии: метрики соседей N_b / N_c / N_h и вердикт по §6."""
    sl_vals = sorted(grid_is["sl"].unique())
    tp_vals = sorted(grid_is["tp"].unique())
    i_sl, i_tp = sl_vals.index(v["sl"]), tp_vals.index(v["tp"])
    sl_nb = {sl_vals[i] for i in range(max(0, i_sl - 1), min(len(sl_vals), i_sl + 2))}
    tp_nb = {tp_vals[i] for i in range(max(0, i_tp - 1), min(len(tp_vals), i_tp + 2))}

    g = grid_is[grid_is["pair"] == v["pair"]]
    nb = g[(g["cross"] == v["cross"]) & (g["hd"] == v["hd"])
           & g["sl"].isin(sl_nb) & g["tp"].isin(tp_nb)
           & ~((g["sl"] == v["sl"]) & (g["tp"] == v["tp"]))]
    ci = CROSS_ORDER.index(v["cross"])
    cross_nb = [CROSS_ORDER[i] for i in (ci - 1, ci + 1) if 0 <= i < len(CROSS_ORDER)]
    nc = g[g["cross"].isin(cross_nb) & (g["sl"] == v["sl"]) & (g["tp"] == v["tp"])
           & (g["hd"] == v["hd"])]
    nh = g[(g["cross"] == v["cross"]) & (g["sl"] == v["sl"]) & (g["tp"] == v["tp"])
           & (g["hd"] != v["hd"])]
    own = g[(g["cross"] == v["cross"]) & (g["sl"] == v["sl"]) & (g["tp"] == v["tp"])
            & (g["hd"] == v["hd"])]["sumR_IS"]
    own_val = float(own.iloc[0]) if len(own) else float("nan")

    med_nb = float(nb["sumR_IS"].median()) if len(nb) else float("nan")
    share_pos = float((nb["sumR_IS"] > 0).mean()) if len(nb) else float("nan")
    nc_vals = nc["sumR_IS"].tolist()
    fail = (not len(nb)) or med_nb <= 0 or share_pos < 0.5 or (len(nc_vals) > 0
            and all(x <= 0 for x in nc_vals))
    return {"pair": v["pair"], "version_sumR_IS": own_val, "n_nb": len(nb),
            "med_nb": med_nb, "share_nb_pos": share_pos,
            "ratio_med_nb": med_nb / own_val if own_val else float("nan"),
            "nc_vals": ";".join(f"{x:.1f}" for x in nc_vals),
            "nh_val": float(nh["sumR_IS"].iloc[0]) if len(nh) else float("nan"),
            "skip1": "FAIL" if fail else "PASS"}


def perm_test(df: pd.DataFrame, pairs: list[str]) -> pd.DataFrame:
    """Перестановочный тест §6: max ΣR_IS пары против нулевой модели (200 перестановок).

    Перестановка — значений sumR между парами внутри ячейки (вариант × год); варианты и
    структура лет сохраняются, принадлежность результата паре рвётся.
    """
    d = df[df["year"].isin(IS_YEARS) & df["pair"].isin(pairs)].copy()
    d["variant"] = d["cross"] + "|" + d["sl"].astype(str) + "|" + d["tp"].astype(str) \
        + "|h" + d["hd"].astype(str)
    # матрица (variant, year) × pair; NaN там, где у пары нет данных ячейки
    mat = d.pivot_table(index=["variant", "year"], columns="pair", values="sumR",
                        aggfunc="first")
    years = mat.index.get_level_values("year").to_numpy()
    variants = mat.index.get_level_values("variant").to_numpy()
    arr = mat.to_numpy()                      # (cells, n_pairs)
    n_cells, n_pairs = arr.shape

    def max_sum_is(a: np.ndarray) -> np.ndarray:
        """ΣR_IS по (variant, pair) → max по вариантам для каждой пары."""
        s = pd.DataFrame(a, columns=mat.columns)
        s["variant"] = variants
        agg = s.groupby("variant").sum(min_count=1)   # ΣR_IS каждого варианта
        return agg.max(axis=0).to_numpy()

    t_fact = max_sum_is(arr)
    rng = np.random.default_rng(SEED)
    t_null = np.empty((N_PERM, n_pairs))
    for k in range(N_PERM):
        p = arr.copy()
        for i in range(n_cells):
            row = p[i]
            idx = np.where(~np.isnan(row))[0]
            row[idx] = row[rng.permutation(idx)]       # перестановка только заполненных
        t_null[k] = max_sum_is(p)
    p95 = np.nanpercentile(t_null, 95, axis=0)
    p90 = np.nanpercentile(t_null, 90, axis=0)
    pval = np.nanmean(t_null >= t_fact[None, :], axis=0)
    return pd.DataFrame({"pair": mat.columns, "T_fact": t_fact, "p95_null": p95,
                         "p90_null": p90, "p_value": pval,
                         "perm": np.where(t_fact > p95, "PASS", "FAIL"),
                         "perm_p90": np.where(t_fact > p90, "PASS", "FAIL")})


def main() -> None:
    ap = argparse.ArgumentParser(description="Антифит M2 ветки MACross-2H (§6 журнала)")
    ap.add_argument("--edge-dir", default="analytics/runs", help="каталог с edge_sl/, edge_map_b2/, edge_map/")
    ap.add_argument("--ref", default="analytics/runs/edge_sl/top20_2h_usdt_s100x3.csv")
    ap.add_argument("--out", default="analytics/runs/m2h/antifit")
    args = ap.parse_args()

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    grid = load_grid(Path(args.edge_dir))
    versions = parse_ref(Path(args.ref))
    grid_is = sum_is(grid)

    sk = pd.DataFrame([skip1_row(grid_is, v) for _, v in versions.iterrows()])
    pm = perm_test(grid, versions["pair"].tolist())
    res = sk.merge(pm, on="pair").merge(versions, on="pair")
    res["pool"] = np.where((res["skip1"] == "PASS") & (res["perm"] == "PASS"), "IN", "OUT")
    res.to_csv(out / "antifit_20pairs.csv", index=False)

    cols = ["pair", "cross", "sl", "tp", "hd", "version_sumR_IS", "n_nb", "med_nb",
            "share_nb_pos", "nc_vals", "nh_val", "skip1", "T_fact", "p95_null",
            "p90_null", "p_value", "perm", "perm_p90", "pool"]
    with pd.option_context("display.width", 200, "display.max_columns", 30):
        print(res[cols].to_string(index=False))
    print(f"\nв пул M2 вошло: {int((res['pool'] == 'IN').sum())} из {len(res)}; "
          f"skip-1 PASS {int((res['skip1'] == 'PASS').sum())}, "
          f"перестановочный PASS {int((res['perm'] == 'PASS').sum())} "
          f"(ожидание нулевой модели ~1 из 20)")


if __name__ == "__main__":
    main()
