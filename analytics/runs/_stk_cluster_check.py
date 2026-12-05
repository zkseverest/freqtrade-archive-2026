"""
Проверка отобранных наборов на эффект замещения (Прадо гл. 8.3): кластеризованная важность.

ЗАЧЕМ. Отбор по gain-важности выбирает из группы коррелированных признаков одного «победителя»
случайно. Тогда низкое пересечение наборов между парами (Жаккар 0.111 по именам) может означать
не пар-специфичность, а замену представителя внутри одной и той же группы. Проверка: схлопнуть
признаки в кластеры по корреляции и пересчитать пересечение НА УРОВНЕ КЛАСТЕРОВ.

КАК. Матрица признаков берётся на барах креста, ранжируется внутри пары (перцентиль по всей
истории — убирает разницу масштабов между парами), объединяется в панель; кластеры — иерархическая
кластеризация по расстоянию 1−|ρ_spearman| с порогом `--corr-thr`. Далее для каждой пары её набор
отображается в множество кластеров, и считаются те же меры пересечения.

ЗАПУСК
  python3 analytics/runs/_stk_cluster_check.py --dir analytics/runs/stk2 \
      --sets feature_sets_k15_own.json --corr-thr 0.7
"""
from __future__ import annotations

import argparse
import itertools
import json
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

import numpy as np
import pandas as pd
from scipy.cluster.hierarchy import fcluster, linkage
from scipy.spatial.distance import squareform

_ROOT = Path(__file__).resolve().parents[2]
for _p in (str(_ROOT), str(_ROOT / "analytics")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from feature_lab.core.pipeline import build_all_groups          # noqa: E402
from analytics.signals.ma_cross_any import compute as cross_mask  # noqa: E402

GROUPS = ["ma_geometry", "ma_geometry_ext", "ma_cross_context"]


def event_matrix(pairs: list[str], data_dir: str, cache: Path) -> pd.DataFrame:
    """Признаки на барах креста всех пар; внутри пары — перцентильный ранг (масштаб убран)."""
    if cache.exists():
        return pd.read_parquet(cache)
    frames = []
    for pair in pairs:
        df = pd.read_feather(Path(data_dir) / f"{pair}_USDT_USDT-4h-futures.feather").set_index("date")
        df = df[~df.index.duplicated(keep="first")].sort_index()
        X, _ = build_all_groups(df, GROUPS)
        m = cross_mask(df).fillna(False).to_numpy(bool)
        E = X[m].rank(pct=True)                       # ранг внутри пары по её событиям
        E["pair"] = pair
        frames.append(E)
        print(f"  {pair}: событий {len(E)}", flush=True)
    out = pd.concat(frames)
    out.to_parquet(cache)
    return out


def cluster_features(E: pd.DataFrame, thr: float) -> pd.Series:
    """Кластеры признаков по расстоянию 1−|ρ| (усреднённая связь); возвращает feature → cluster_id."""
    X = E.drop(columns=["pair"])
    X = X.loc[:, X.notna().mean() > 0.9].dropna(axis=1, how="any") if X.isna().any().any() else X
    corr = X.corr(method="spearman").abs().fillna(0.0)
    d = 1.0 - corr.to_numpy()
    np.fill_diagonal(d, 0.0)
    d = (d + d.T) / 2.0
    Z = linkage(squareform(d, checks=False), method="average")
    lab = fcluster(Z, t=1.0 - thr, criterion="distance")
    return pd.Series(lab, index=corr.columns, name="cluster")


def jac(a: set, b: set) -> float:
    return len(a & b) / len(a | b) if (a | b) else np.nan


def main() -> None:
    ap = argparse.ArgumentParser(description="Кластеризованная проверка наборов (Прадо гл. 8.3)")
    ap.add_argument("--dir", required=True)
    ap.add_argument("--sets", default="feature_sets_k15_own.json")
    ap.add_argument("--extra-sets", dest="extra_sets", default="")
    ap.add_argument("--pairs", default="XLM,XRP,ATOM,AVAX,DOGE,BAND,FIL,SOL,LINK")
    ap.add_argument("--data-dir", dest="data_dir",
                    default="/home/dev/trade/user-data-ai/data/binance/futures")
    ap.add_argument("--corr-thr", dest="corr_thr", type=float, default=0.7)
    args = ap.parse_args()

    d = Path(args.dir)
    pairs = [p.strip() for p in args.pairs.split(",")]
    E = event_matrix(pairs, args.data_dir, d / "_events_matrix.parquet")
    print(f"панель событий: {len(E)} строк, {E.shape[1]-1} признаков")

    for thr in sorted({args.corr_thr, 0.5, 0.6, 0.8}):
        cl = cluster_features(E, thr)
        sets = json.load(open(d / args.sets))["sl"]
        own = {k: v for k, v in sets.items() if k != "__panel__"}
        names, clusters = {}, {}
        for p, feats in own.items():
            f = [x for x in feats if x in cl.index]
            names[p] = set(f)
            clusters[p] = set(cl[f].tolist())
        jn = [jac(names[a], names[b]) for a, b in itertools.combinations(own, 2)]
        jc = [jac(clusters[a], clusters[b]) for a, b in itertools.combinations(own, 2)]
        n_cl = cl.nunique()
        print(f"\n=== порог |ρ| ≥ {thr}: кластеров {n_cl} из {len(cl)} признаков ===")
        print(f"Жаккар между парами: ПО ИМЕНАМ {np.median(jn):.3f} "
              f"[{np.min(jn):.3f}…{np.max(jn):.3f}]  →  ПО КЛАСТЕРАМ {np.median(jc):.3f} "
              f"[{np.min(jc):.3f}…{np.max(jc):.3f}]")
        print(f"кластеров в наборе пары: {np.mean([len(v) for v in clusters.values()]):.1f} из 15 признаков")
        # сколько кластеров общие у большинства пар
        allc = pd.Series([c for v in clusters.values() for c in v]).value_counts()
        print(f"кластеров в наборах ≥5 пар из 9: {int((allc >= 5).sum())}; "
              f"≥7 пар: {int((allc >= 7).sum())}")
        if abs(thr - args.corr_thr) < 1e-9:
            rows = []
            for p in sorted(own):
                rows.append({"pair": p, "n_features": len(names[p]),
                             "n_clusters": len(clusters[p]),
                             "clusters": ",".join(map(str, sorted(clusters[p])))})
            pd.DataFrame(rows).to_csv(d / "cluster_check_pairs.csv", index=False)
            grp = (pd.DataFrame({"feature": cl.index, "cluster": cl.to_numpy()})
                   .groupby("cluster").feature.apply(lambda s: ", ".join(
                       sorted(x.split("__")[-1] for x in s))))
            grp.to_csv(d / "cluster_members.csv")
            big = grp[grp.str.count(",") >= 2]
            print(f"\nкрупные кластеры (≥3 признака), всего {len(big)}:")
            for cid, members in big.items():
                print(f"  [{cid}] {members[:150]}")


if __name__ == "__main__":
    main()
