"""
XLM VolState — P7 «карманы на провалах» (замысел пользователя; журнал §9 шаг B).

Идея: не классификатор на всех барах, а реверс-инжиниринг провальных участков — какие ОДИНОЧНЫЕ пороги и
ПАРЫ признаков (взаимодействия) выделяют бары «в провале» (разметка H-A `A_d30_pf`, лайт с42) заметно чаще
базовой доли, и переносится ли это на следующий год.

Walk-forward: для каждого тестового года Y ∈ {2023, 2024, 2025} (+2026 информация) терцильные пороги признаков
и отбор правил делаются на годах < Y, проверка — на Y.
Правила: `f ∈ bin` (3 бина) и `f1 ∈ bin_i ∧ f2 ∈ bin_j` (9 комбинаций) по всем признакам лаб-набора + vol_rank.
Отбор на обучении: покрытие 5–30 % баров, lift = P(провал | правило) / P(провал) ≥ LIFT_TR, и lift > 1 в каждом
обучающем году (устойчивость). Проверка на Y: lift_Y ≥ LIFT_TE и выше плацебо — p95 lift при N_PLACEBO
циркулярных сдвигах меток Y (тот же порядок баров, та же автокорреляция меток). Честность: печатается,
сколько правил прошло против ожидаемого по случайности (5 % от проверенных).

Выход: analytics/runs/xlm_vg/pockets/{rules_<Y>.csv, summary.txt, pocket_<id>.csv (флаг «бар в кармане»
по walk-forward порогам — колонка regime_bad_prob 1/0 для гейта стратегии, годы без правила = NaN)}.

Запуск: python3 analytics/runs/_xvg_pockets.py [--placebo 200] [--top 5]
"""
from __future__ import annotations

import argparse
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade/analytics/runs")
from _xvg_l2_screen import YEARS, build_features, load_bars  # noqa: E402
from _xvg_l2_detector import SCREEN  # noqa: E402

OUT = Path("/home/dev/trade/analytics/runs/xlm_vg/pockets")
TEST_YEARS = [2023, 2024, 2025, 2026]
IS_YEARS = [2023, 2024, 2025]
COV_MIN, COV_MAX = 0.05, 0.30
LIFT_TR, LIFT_TE = 1.3, 1.2


def bins_from_train(X: np.ndarray, train: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Терцильные пороги по обучающим барам; бины 0/1/2 для всех баров."""
    q = np.nanpercentile(X[train], [100 / 3, 200 / 3], axis=0)          # (2, n_feat)
    B = (X > q[0]).astype(np.int8) + (X > q[1]).astype(np.int8)
    return B, q


def rule_stats(masks: np.ndarray, y: np.ndarray, sel: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Покрытие и lift правил (столбцы masks) на барах sel."""
    m = masks[sel]
    yy = y[sel]
    cov = m.mean(axis=0)
    hits = m.astype(np.float64).T @ yy
    rate = np.divide(hits, m.sum(axis=0), out=np.full(masks.shape[1], np.nan), where=m.sum(axis=0) > 0)
    base = yy.mean()
    return cov, rate / base


def enumerate_rules(B: np.ndarray, y: np.ndarray, train: np.ndarray, years: np.ndarray,
                    train_years: list[int]) -> list[tuple[int, int, int, int]]:
    """Отбор правил на обучении: одиночные и парные; возвращает список (i, bi, j, bj), j = -1 для одиночных."""
    n_feat = B.shape[1]
    kept: list[tuple[int, int, int, int]] = []
    yr_masks = [(years == ty) & train for ty in train_years]

    def check(masks: np.ndarray, ids: list[tuple[int, int, int, int]]) -> None:
        cov, lift = rule_stats(masks, y, train)
        ok = (cov >= COV_MIN) & (cov <= COV_MAX) & (lift >= LIFT_TR)
        if not ok.any():
            return
        for ym in yr_masks:                                   # lift > 1 в каждом обучающем году
            _, l_y = rule_stats(masks[:, ok], y, ym)
            sub = ok[ok].copy()
            sub &= np.nan_to_num(l_y, nan=0.0) > 1.0
            idx = np.flatnonzero(ok)
            ok[idx[~sub]] = False
        kept.extend(ids[k] for k in np.flatnonzero(ok))

    for i in range(n_feat):
        for bi in range(3):
            m1 = B[:, i] == bi
            check(m1[:, None], [(i, bi, -1, -1)])
            if i + 1 >= n_feat:
                continue
            for bj in range(3):
                M2 = (B[:, i + 1:] == bj)
                masks = m1[:, None] & M2
                ids = [(i, bi, j, bj) for j in range(i + 1, n_feat)]
                check(masks, ids)
    return kept


def build_masks(B: np.ndarray, rules: list[tuple[int, int, int, int]]) -> np.ndarray:
    """Булева матрица (бары × правила)."""
    cols = []
    for i, bi, j, bj in rules:
        m = B[:, i] == bi
        if j >= 0:
            m = m & (B[:, j] == bj)
        cols.append(m)
    return np.column_stack(cols) if cols else np.zeros((B.shape[0], 0), bool)


def placebo_p95(masks: np.ndarray, y: np.ndarray, sel: np.ndarray, n: int, rng: np.random.Generator) -> np.ndarray:
    """p95 lift при циркулярных сдвигах меток внутри тестового года."""
    m = masks[sel].astype(np.float64)
    yy = y[sel]
    cnt = m.sum(axis=0)
    base = yy.mean()
    lifts = np.empty((n, masks.shape[1]))
    for k in range(n):
        ys = np.roll(yy, int(rng.integers(1, len(yy) - 1)))
        lifts[k] = np.divide(m.T @ ys, cnt, out=np.zeros(masks.shape[1]), where=cnt > 0) / base
    return np.percentile(lifts, 95, axis=0)


def rule_name(r: tuple[int, int, int, int], names: list[str]) -> str:
    """Читаемое имя правила."""
    lab = {0: "низ", 1: "сред", 2: "верх"}
    s = f"{names[r[0]]}∈{lab[r[1]]}"
    if r[2] >= 0:
        s += f" ∧ {names[r[2]]}∈{lab[r[3]]}"
    return s


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--labeling", default="A_d30_pf")
    ap.add_argument("--placebo", type=int, default=200)
    ap.add_argument("--top", type=int, default=5, help="сколько правил (по числу пройденных IS-лет, затем lift) записать в CSV карманов")
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(args.seed)

    bars = load_bars()
    F_full = build_features(bars)
    years_all = bars["date"].dt.year.to_numpy()
    m_rng = (years_all >= YEARS[0]) & (years_all <= YEARS[-1])
    F = F_full.loc[m_rng].reset_index(drop=True).ffill().bfill()
    dates = bars.loc[m_rng, "date"].reset_index(drop=True)
    years = years_all[m_rng]
    names = list(F.columns)
    X = F.to_numpy(float)
    L = pd.read_csv(SCREEN / "labels.csv")
    lab = L[f"s42_{args.labeling}"].to_numpy(float)
    labeled = np.isfinite(lab)
    y = np.nan_to_num(lab, nan=0.0)

    all_rules: dict[tuple, dict] = {}
    lines = [f"карманы: разметка {args.labeling} · признаков {len(names)} · плацебо {args.placebo} · "
             f"отбор: покрытие {COV_MIN}–{COV_MAX}, lift ≥ {LIFT_TR} (и >1 в каждом обучающем году); проверка: lift ≥ {LIFT_TE} и > плацебо p95"]
    flags: dict[tuple, np.ndarray] = {}
    for ty in TEST_YEARS:
        train_years = [yy for yy in YEARS if yy < ty]
        train = np.isin(years, train_years) & labeled
        test = (years == ty) & labeled
        B, _ = bins_from_train(X, train)
        kept = enumerate_rules(B, y, train, years, train_years)
        masks = build_masks(B, kept)
        cov_te, lift_te = rule_stats(masks, y, test) if kept else (np.array([]), np.array([]))
        p95 = placebo_p95(masks, y, test, args.placebo, rng) if kept else np.array([])
        cov_tr, lift_tr = rule_stats(masks, y, train) if kept else (np.array([]), np.array([]))
        passed = (np.nan_to_num(lift_te, nan=0.0) >= LIFT_TE) & (np.nan_to_num(lift_te, nan=0.0) > p95)
        df = pd.DataFrame({"rule": [rule_name(r, names) for r in kept], "cov_train": cov_tr, "lift_train": lift_tr,
                           "cov_test": cov_te, "lift_test": lift_te, "placebo_p95": p95, "pass": passed})
        df.sort_values(["pass", "lift_test"], ascending=[False, False]).to_csv(OUT / f"rules_{ty}.csv", index=False)
        n_pass = int(passed.sum())
        lines.append(f"{ty}: обучение {train_years}, правил отобрано {len(kept)}, прошли на {ty}: {n_pass} "
                     f"(ожидание по случайности ≈ {0.05 * len(kept):.0f}); базовая доля провала {y[test].mean():.3f}")
        for k, r in enumerate(kept):
            d = all_rules.setdefault(r, {"rule": rule_name(r, names)})
            d[f"lift_{ty}"] = float(lift_te[k]) if np.isfinite(lift_te[k]) else np.nan
            d[f"cov_{ty}"] = float(cov_te[k])
            d[f"pass_{ty}"] = bool(passed[k])
            # флаг «бар в кармане» для тестового года по walk-forward порогам
            f = flags.setdefault(r, np.full(len(F), np.nan))
            f[years == ty] = masks[years == ty, k].astype(float)

    R = pd.DataFrame(all_rules.values())
    if not R.empty:
        for yy in TEST_YEARS:                                   # правило могло не отобраться в каком-то году → NaN
            if f"pass_{yy}" in R:
                R[f"pass_{yy}"] = R[f"pass_{yy}"].fillna(False).astype(bool)
        R["n_pass_is"] = sum(R[f"pass_{yy}"].astype(int) if f"pass_{yy}" in R else 0 for yy in IS_YEARS)
        R["n_cand_is"] = sum(R[f"lift_{yy}"].notna().astype(int) if f"lift_{yy}" in R else 0 for yy in IS_YEARS)
        R["lift_is_min"] = R[[f"lift_{yy}" for yy in IS_YEARS if f"lift_{yy}" in R]].min(axis=1)
        R = R.sort_values(["n_pass_is", "lift_is_min"], ascending=[False, False])
        R.to_csv(OUT / "rules_all.csv", index=False)
        lines.append(f"правил всего {len(R)}; прошли ≥2 IS-лет: {(R['n_pass_is'] >= 2).sum()}; 3 из 3: {(R['n_pass_is'] == 3).sum()}")
        lines.append("топ по числу пройденных IS-лет и min lift:")
        lines.append(R.head(15).round(3).to_string(index=False))
        # CSV карманов для гейта: топ-N правил с n_pass_is ≥ 2
        top = R[R["n_pass_is"] >= 2].head(args.top)
        for k, (_, row) in enumerate(top.iterrows()):
            key = next(r for r, d in all_rules.items() if d["rule"] == row["rule"])
            pd.DataFrame({"date": dates, "regime_bad_prob": flags[key]}).to_csv(OUT / f"pocket_{k + 1}.csv", index=False)
            lines.append(f"pocket_{k + 1}.csv ← {row['rule']}")
    (OUT / "summary.txt").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
