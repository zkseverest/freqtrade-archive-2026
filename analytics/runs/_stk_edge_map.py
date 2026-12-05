"""
Карта эджа базы MACross (путь В, §17 журнала ветки): пары × кресты × таймфреймы, БЕЗ ML.

ЗАЧЕМ. §13.1: база (голый крест 10/50 на 4h) убыточна в 3 годах из 4 — фильтровать нечего.
Прежде чем строить большой стек, нужен вход с преимуществом: перебор крестов EMA и таймфреймов
по всем парам с достаточной историей, метка и издержки — ровно как в стенде (`ma_cross_outcome`).

ЧТО СЧИТАЕТСЯ. Для каждой комбинации пара × TF × крест: исход каждого креста в R-единицах
(вход по open следующего бара, SL 1.5 ATR14 / TP 3.0 ATR14, тайм-барьер 4 СУТОК на любом TF,
издержки 0.12 % round-trip) → по годам: N, ΣR, PF_R, WR, maxDD_R.

ГЕЙТ (пре-регистрация, §17.2): «эдж есть», если на IS 2023–2025 PF_R ≥ 1.1 не менее чем в 2 годах
из 3 И PF_R ≥ 0.9 во всех трёх И N ≥ 40 событий/год. 2021–2022 и 2026 — информационно.

ЗАПУСК
  python3 analytics/runs/_stk_edge_map.py --data-dir <futures-dir> --out analytics/runs/edge_map
  # сетка по умолчанию: TF {2h, 4h} × кресты {5/20, 8/34, 10/50, 20/100} × все пары с историей
"""
from __future__ import annotations

import argparse
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

import numpy as np
import pandas as pd

_ROOT = Path(__file__).resolve().parents[2]
for _p in (str(_ROOT), str(_ROOT / "analytics")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from target_lab.targets.ma_cross_outcome import compute as outcome_compute  # noqa: E402

CROSSES: list[tuple[int, int]] = [(5, 20), (8, 34), (10, 50), (20, 100)]
BARS_PER_DAY = {"2h": 12, "4h": 6}
IS_YEARS = (2023, 2024, 2025)


def pf_r(r: np.ndarray) -> float:
    """Profit factor в R-единицах."""
    pos, neg = float(np.sum(r[r > 0])), float(-np.sum(r[r < 0]))
    return pos / neg if neg > 0 else (float("inf") if pos > 0 else float("nan"))


def maxdd_r(r: np.ndarray) -> float:
    """Максимальная просадка кумулятивного ряда R."""
    if r.size == 0:
        return 0.0
    cum = np.cumsum(r)
    peak = np.maximum.accumulate(np.concatenate([[0.0], cum]))[1:]
    return float(np.max(peak - cum))


def load(data_dir: Path, pair: str, tf: str) -> pd.DataFrame:
    """Feather пары на TF: индекс date, дедуп, сортировка; пустой df, если файла нет."""
    p = data_dir / f"{pair}_USDT_USDT-{tf}-futures.feather"
    if not p.exists():
        return pd.DataFrame()
    df = pd.read_feather(p).set_index("date")
    return df[~df.index.duplicated(keep="first")].sort_index()


def main() -> None:
    ap = argparse.ArgumentParser(description="Карта эджа базы MACross (§17)")
    ap.add_argument("--data-dir", dest="data_dir",
                    default="/home/dev/trade/user-data-ai/data/binance/futures")
    ap.add_argument("--pairs", default="", help="через запятую; пусто — все *-4h-futures.feather")
    ap.add_argument("--tfs", default="2h,4h")
    ap.add_argument("--barriers", default="1.5/3.0",
                    help="список SL/TP в ATR через запятую, например '2/4,2.5/5,3/6'")
    ap.add_argument("--horizon-days", dest="horizon_days", default="4",
                    help="тайм-барьер в СУТКАХ, список через запятую")
    ap.add_argument("--min-history", dest="min_history", default="2022-07-01",
                    help="первый бар не позже этой даты — иначе пара пропускается")
    ap.add_argument("--out", default=str(_ROOT / "analytics/runs/edge_map"))
    args = ap.parse_args()

    data_dir = Path(args.data_dir)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    if args.pairs:
        pairs = [p.strip() for p in args.pairs.split(",")]
    else:
        pairs = sorted(f.name.split("_")[0] for f in data_dir.glob("*-4h-futures.feather"))
    tfs = [t.strip() for t in args.tfs.split(",")]
    barriers = [(float(a), float(b)) for a, b in
                (x.split("/") for x in args.barriers.split(","))]
    hdays = [int(x) for x in args.horizon_days.split(",")]
    min_hist = pd.Timestamp(args.min_history, tz="UTC")

    rows: list[dict] = []
    for pair in pairs:
        for tf in tfs:
            df = load(data_dir, pair, tf)
            if df.empty:
                print(f"{pair} {tf}: нет данных — пропуск", flush=True)
                continue
            if df.index.min() > min_hist:
                print(f"{pair} {tf}: история с {df.index.date.min()} — пропуск", flush=True)
                continue
            for sp, lp in CROSSES:
                for sl_m, tp_m in barriers:
                    for hd in hdays:
                        r = outcome_compute(df, horizon=hd * BARS_PER_DAY[tf],
                                            sl_mult=sl_m, tp_mult=tp_m,
                                            cost_frac=0.0012, short=sp, long=lp, kind="ema")
                        ev = r[(r != 0) & r.notna()]
                        yr = ev.index.year
                        for y in sorted(set(yr)):
                            g = ev[yr == y].to_numpy(float)
                            rows.append({"pair": pair, "tf": tf, "cross": f"e{sp}/{lp}",
                                         "sl": sl_m, "tp": tp_m, "hd": hd, "year": int(y),
                                         "n": len(g), "sumR": round(float(g.sum()), 2),
                                         "pf_r": round(pf_r(g), 3),
                                         "wr": round(float((g > 0).mean()), 4) if len(g) else np.nan,
                                         "maxdd_r": round(maxdd_r(g), 2)})
            print(f"{pair} {tf}: готово ({len(df)} баров)", flush=True)

    t = pd.DataFrame(rows)
    t.to_csv(out / "edge_map_by_year.csv", index=False)

    # ── гейт §17.2
    is_t = t[t.year.isin(IS_YEARS)]
    keys = ["pair", "tf", "cross"] + (["sl", "hd"] if "sl" in t.columns else [])
    g = (is_t.groupby(keys)
         .agg(years=("year", "nunique"), n_min=("n", "min"),
              pf_min=("pf_r", "min"),
              pf_ge_11=("pf_r", lambda s: int((s >= 1.1).sum())),
              sumR_IS=("sumR", "sum"), pf_med=("pf_r", "median"))
         .reset_index())
    g["gate"] = ((g.years == 3) & (g.pf_ge_11 >= 2) & (g.pf_min >= 0.9) & (g.n_min >= 40))
    info26 = (t[t.year == 2026].set_index(keys)[["sumR", "pf_r"]]
              .rename(columns={"sumR": "sumR_2026", "pf_r": "pf_2026"}))
    g = g.set_index(keys).join(info26).reset_index()
    g.sort_values(["gate", "sumR_IS"], ascending=[False, False]).to_csv(
        out / "edge_map_gate.csv", index=False)

    passed = g[g.gate]
    print(f"\nкомбинаций проверено: {len(g)}; ГЕЙТ ПРОЙДЕН: {len(passed)} "
          f"({passed.pair.nunique()} пар)" if len(g) else "нет данных")
    if len(passed):
        cols = keys + ["n_min", "pf_med", "pf_min", "sumR_IS", "sumR_2026", "pf_2026"]
        print(passed.sort_values("sumR_IS", ascending=False)[cols].to_string(index=False))
    print(f"\nCSV: {out}/edge_map_by_year.csv, edge_map_gate.csv")


if __name__ == "__main__":
    main()
