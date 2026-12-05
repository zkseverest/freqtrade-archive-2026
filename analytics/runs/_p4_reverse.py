"""
P-4 (Часть 2, журнал MACrossFreqAI_4h_ETH_Part2.md §2.4) — диагностический реверс-инжиниринг.

⛔ Гардрейл: анализ ОПИСАТЕЛЬНЫЙ. Результаты сравниваются с наборами признаков движка,
но в отбор конфигураций не идут (selection bias на 4 годах).

P-4a: для каждого признака — AUC и KS разделения прибыльных/убыточных событий (метка T40,
      прибыльное = R > 0) ПО ГОДАМ + плацебо (циркулярный сдвиг метки по событиям, p95).
P-4b: in-sample XGB на всех событиях 4 лет → gain-важность (среднее по 5 сидам)
      + пермутационная важность.
P-4d: сравнение топ-15 P-4b с составами наборов движка (weights/context/axes/top23).

Запуск:  cd /home/dev/trade && python3 analytics/runs/_p4_reverse.py
Выходы:  analytics/runs/p4/p4a_auc_by_year.csv · p4b_insample_fi.csv · p4d_overlap.txt
"""
from __future__ import annotations

import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

import numpy as np
import pandas as pd
from scipy.stats import ks_2samp, mannwhitneyu, spearmanr
from xgboost import XGBRegressor

sys.path.insert(0, "/home/dev/trade/analytics")
sys.path.insert(0, "/home/dev/trade")

from feature_lab.core.pipeline import build_all_groups  # noqa: E402
from target_lab.targets.ma_cross_outcome import compute as t40  # noqa: E402
from analytics.signals.ma_cross_any import compute as cross_mask  # noqa: E402

DATA = "/home/dev/trade/user_data/data/binance/futures/ETH_USDT_USDT-4h-futures.feather"
GROUPS = ["ma_geometry", "ma_geometry_ext", "ma_cross_context"]
OUT = Path("/home/dev/trade/analytics/runs/p4")
YEARS = [2023, 2024, 2025, 2026]
N_PLACEBO = 200
SEEDS = (42, 43, 44, 45, 46)


def _auc(x: np.ndarray, pos: np.ndarray) -> float:
    """AUC признака x против бинарной метки pos (Mann-Whitney)."""
    a, b = x[pos], x[~pos]
    if len(a) < 5 or len(b) < 5:
        return float("nan")
    u = mannwhitneyu(a, b, alternative="two-sided").statistic
    return float(u / (len(a) * len(b)))


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    df = pd.read_feather(DATA).set_index("date")
    df = df[~df.index.duplicated(keep="first")].sort_index()

    X, _ = build_all_groups(df, GROUPS)          # (raw, reduced) — берём raw, как движок
    y = t40(df)                                     # дефолты = каркас базы (1.5/3.0, h24)
    ev = cross_mask(df) & y.notna()
    Xe, ye = X.loc[ev], y.loc[ev]
    yr = pd.Series(Xe.index.year, index=Xe.index)
    pos_all = (ye > 0).to_numpy()
    print(f"событий: {len(Xe)} · признаков: {Xe.shape[1]} · прибыльных: {pos_all.sum()} "
          f"({100 * pos_all.mean():.1f}%)")

    # ── P-4a: AUC/KS по годам + плацебо ──
    rows = []
    rng = np.random.default_rng(7)
    for feat in Xe.columns:
        r: dict = {"feature": feat}
        for year in YEARS:
            m = (yr == year).to_numpy()
            x, p = Xe[feat].to_numpy()[m], pos_all[m]
            if m.sum() < 15 or p.sum() < 5 or (~p).sum() < 5:
                r[f"auc_{year}"] = r[f"ks_{year}"] = np.nan
                continue
            r[f"auc_{year}"] = _auc(x, p)
            r[f"ks_{year}"] = float(ks_2samp(x[p], x[~p]).statistic)
        x_all = Xe[feat].to_numpy()
        r["auc_pool"] = _auc(x_all, pos_all)
        # плацебо: циркулярный сдвиг метки по последовательности событий
        n = len(pos_all)
        shifts = rng.integers(5, n - 5, size=N_PLACEBO)
        r["auc_placebo_p95"] = float(np.percentile(
            [abs(_auc(x_all, np.roll(pos_all, s)) - 0.5) for s in shifts], 95)) + 0.5
        rows.append(r)
    a = pd.DataFrame(rows)
    # устойчивость: |AUC-0.5| выше плацебо И знак совпадает во всех годах с данными
    dev = a[[f"auc_{y}" for y in YEARS]].sub(0.5)
    a["years_same_sign"] = np.sign(dev).abs().sum(axis=1).where(
        np.sign(dev).nunique(axis=1).le(1), 0).fillna(0)
    a["above_placebo"] = (a["auc_pool"].sub(0.5).abs() + 0.5) > a["auc_placebo_p95"]
    a.sort_values("auc_pool", key=lambda s: (s - 0.5).abs(), ascending=False, inplace=True)
    a.to_csv(OUT / "p4a_auc_by_year.csv", index=False)

    # ── P-4b: in-sample XGB, gain (5 сидов) + пермутация ──
    Xn = Xe.fillna(0.0)
    gains = pd.DataFrame(index=Xn.columns)
    for s in SEEDS:
        m = XGBRegressor(n_estimators=400, learning_rate=0.03, max_depth=4,
                         min_child_weight=max(2, int(0.02 * len(Xn))), subsample=0.8,
                         colsample_bytree=0.8, reg_lambda=2.0, tree_method="hist",
                         n_jobs=8, verbosity=0, random_state=s)
        m.fit(Xn, ye)
        gains[f"s{s}"] = pd.Series(m.feature_importances_, index=Xn.columns)
    fi = pd.DataFrame({"gain_mean": gains.mean(axis=1), "gain_std": gains.std(axis=1)})
    # пермутационная важность на том же in-sample (сид 42): падение Spearman(pred, y)
    m = XGBRegressor(n_estimators=400, learning_rate=0.03, max_depth=4,
                     min_child_weight=max(2, int(0.02 * len(Xn))), subsample=0.8,
                     colsample_bytree=0.8, reg_lambda=2.0, tree_method="hist",
                     n_jobs=8, verbosity=0, random_state=42)
    m.fit(Xn, ye)
    base_ic = spearmanr(m.predict(Xn), ye).correlation
    rng = np.random.default_rng(42)
    perm = {}
    for feat in Xn.columns:
        Xp = Xn.copy()
        Xp[feat] = rng.permutation(Xp[feat].to_numpy())
        perm[feat] = base_ic - spearmanr(m.predict(Xp), ye).correlation
    fi["perm_drop"] = pd.Series(perm)
    fi["in_sample_ic"] = base_ic
    fi.sort_values("gain_mean", ascending=False, inplace=True)
    fi.to_csv(OUT / "p4b_insample_fi.csv")

    # ── P-4d: совпадение топ-15 P-4b с наборами движка ──
    # Стратегию нельзя импортировать вне контейнера (нет freqtrade) — читаем FEATURE_SETS текстом
    import re
    src = Path("/home/dev/trade/user-data-ai/strategies_macross/MACrossFreqAI_4h.py").read_text()
    frag = re.search(r'(G, C = .*?FEATURE_SETS\["top32"\].*?\n\))', src, re.S).group(1)
    ns: dict = {}
    exec(frag.replace('FEATURE_SETS: dict[str, list[str]] =', 'FEATURE_SETS ='), ns)
    FEATURE_SETS = ns["FEATURE_SETS"]
    top15 = list(fi.head(15).index)
    lines = [f"in-sample IC модели (сид 42): {base_ic:.3f}",
             f"топ-15 по gain: {top15}", ""]
    for sname in ["weights", "context", "axes", "top23", "geometry", "event_core"]:
        sset = {f.split("__", 1)[-1] if False else f for f in FEATURE_SETS[sname]}
        hit = [f for f in top15 if f in sset]
        lines.append(f"{sname:12s}: пересечение с топ-15 = {len(hit):2d}  {hit}")
    # ранговая корреляция gain-важности с фактом членства в наборах
    (OUT / "p4d_overlap.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    print(f"\nсохранено: {OUT}/p4a_auc_by_year.csv · p4b_insample_fi.csv · p4d_overlap.txt")


if __name__ == "__main__":
    main()
