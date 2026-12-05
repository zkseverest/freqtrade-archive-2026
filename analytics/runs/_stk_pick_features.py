"""
Отбор наборов признаков для фазы Д5 (§10.1) — попарно и на панели, только по окнам обучения.

ПРИНЦИП. Наборы строятся из gain-важности прогонов `--features all129` по окнам ОТБОРНЫХ лет
(по умолчанию 2023–2024) и замораживаются в JSON ДО оценки на 2025 (§10.3 R4). Оценочный год
в отбор не входит — иначе сравнение попарных и панельного наборов было бы подгонкой.

КРИТЕРИЙ. Признак попадает в набор пары, если (а) его медианный ранг по окнам отбора один из
top-k и (б) он входит в top-`--stable-top` хотя бы в `--stable-share` доле окон — фильтр
устойчивости против «одно окно вытащило признак наверх».

ВЫХОД. `feature_sets_k<k>.json` формата
  {"sl": {"__panel__": [...], "XLM": [...], ...}}
плюс `feature_sets_k<k>_report.csv` — что попало в наборы, ранги и доля окон.

ЗАПУСК
  python3 analytics/runs/_stk_pick_features.py --dir analytics/runs/stk2 \
      --fi-pair fi_pair_a129_s42.csv --fi-stack fi_stack_a129_s42.csv --k 14,25
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd


def ranks_by_window(fi: pd.DataFrame, years: tuple[int, ...]) -> pd.DataFrame:
    """Ранги признаков (1 = важнейший) по каждому окну; отсутствующие в дереве — худший ранг."""
    f = fi.copy()
    f["year"] = pd.DatetimeIndex(f["test_start"]).year
    f = f[f.year.isin(years)]
    if f.empty:
        raise SystemExit("нет строк важности за годы отбора")
    piv = f.groupby(["pair", "window_id", "feature"]).gain.sum().unstack("feature").fillna(0.0)
    return piv.rank(axis=1, ascending=False)


def pick(R: pd.DataFrame, k: int, stable_top: int, stable_share: float) -> dict[str, list[str]]:
    """Наборы top-k по медианному рангу с фильтром устойчивости — по каждому уровню индекса."""
    out: dict[str, list[str]] = {}
    for key, g in R.groupby(level=0):
        med = g.median()
        share = (g <= stable_top).mean()
        ok = med[share >= stable_share].sort_values()
        if len(ok) < k:                      # фильтр слишком строг — добираем по медиане ранга
            ok = med.sort_values()
        out[str(key)] = [str(c) for c in ok.index[:k]]
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description="Отбор наборов признаков для Д5 (§10.1)")
    ap.add_argument("--dir", required=True)
    ap.add_argument("--fi-pair", dest="fi_pair", required=True)
    ap.add_argument("--fi-stack", dest="fi_stack", required=True)
    ap.add_argument("--k", default="15")
    ap.add_argument("--select-years", dest="select_years", default="2023,2024")
    ap.add_argument("--stable-top", dest="stable_top", type=int, default=30)
    ap.add_argument("--stable-share", dest="stable_share", type=float, default=0.6)
    ap.add_argument("--head", default="sl")
    args = ap.parse_args()

    d = Path(args.dir)
    years = tuple(int(x) for x in args.select_years.split(","))
    fp = pd.read_csv(d / args.fi_pair)
    fs = pd.read_csv(d / args.fi_stack)
    for f in (fp, fs):
        if "head" in f.columns:
            f.drop(f.index[f["head"] != args.head], inplace=True)

    Rp = ranks_by_window(fp[fp.pair != "STACK"], years)
    Rs = ranks_by_window(fs[fs.pair == "STACK"], years)
    print(f"окон отбора: попарно {Rp.index.get_level_values(1).nunique()}, "
          f"стек {Rs.index.get_level_values(1).nunique()}; признаков {Rp.shape[1]}")

    for k in [int(x) for x in args.k.split(",")]:
        own = pick(Rp, k, args.stable_top, args.stable_share)
        panel = pick(Rs, k, args.stable_top, args.stable_share)["STACK"]
        union = sorted({c for v in own.values() for c in v})
        # третий панельный набор (требование пользователя 2026-08-27: 2–3 набора для стека):
        # «усреднённо-попарный» — top-k по медиане ранга признака, усреднённой по всем парам.
        # Отличается от S-panel (важность стековой модели) и от S-union (объединение попарных):
        # берёт то, что важно попарно В СРЕДНЕМ, не будучи набором ни одной конкретной пары.
        med_rank = Rp.groupby(level=0).median().median()
        cons = [str(c) for c in med_rank.sort_values().index[:k]]
        cnt = pd.Series([c for v in own.values() for c in v]).value_counts()
        half = int(np.ceil(len(own) / 2))
        n_major = int((cnt >= half).sum())

        sets = {"sl": {**own, "__panel__": panel}}
        (d / f"feature_sets_k{k}_own.json").write_text(json.dumps(sets, ensure_ascii=False, indent=1))
        (d / f"feature_sets_k{k}_panel.json").write_text(
            json.dumps({"sl": {"__panel__": panel}}, ensure_ascii=False, indent=1))
        (d / f"feature_sets_k{k}_union.json").write_text(
            json.dumps({"sl": {"__panel__": union}}, ensure_ascii=False, indent=1))
        (d / f"feature_sets_k{k}_cons.json").write_text(
            json.dumps({"sl": {"__panel__": cons}}, ensure_ascii=False, indent=1))

        # отчёт: совпадение попарных наборов между собой и с панельным
        rows = []
        pairs = sorted(own)
        jac_pp = []
        for i in range(len(pairs)):
            for j in range(i + 1, len(pairs)):
                a, b = set(own[pairs[i]]), set(own[pairs[j]])
                jac_pp.append(len(a & b) / len(a | b))
        for p in pairs:
            a, b = set(own[p]), set(panel)
            rows.append({"k": k, "pair": p, "n_own": len(a),
                         "overlap_with_panel": len(a & b),
                         "jaccard_with_panel": round(len(a & b) / len(a | b), 3),
                         "features": ", ".join(sorted(x.split("__")[-1] for x in own[p]))})
        rep = pd.DataFrame(rows)
        rep.to_csv(d / f"feature_sets_k{k}_report.csv", index=False)
        print(f"\nk={k}: панель {len(panel)}, объединение попарных {len(union)}, "
              f"усреднённо-попарный {len(cons)} (в наборы ≥{half} пар входят {n_major} признаков); "
              f"медиана Жаккара между парами {np.median(jac_pp):.3f}, "
              f"медиана Жаккара с панелью {rep.jaccard_with_panel.median():.3f}")
        print("панельный набор (S-panel):", ", ".join(sorted(x.split('__')[-1] for x in panel)))
        print("усреднённо-попарный набор (S-avg):", ", ".join(sorted(x.split('__')[-1] for x in cons)))
        print("объединение попарных (S-union):", len(union), "признаков")
        print(rep[["pair", "overlap_with_panel", "jaccard_with_panel"]].to_string(index=False))


if __name__ == "__main__":
    main()
