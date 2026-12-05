"""
P-9w2, шаг 1 (журнал Ч2 §4.13): переотбор шестёрки признаков методом win6,
но по метке с барьерами rr30 (SL 2.0 / TP 6.0 ATR, горизонт 24) — урок §4.12:
отбор привязан к метке, под новую метку отбор повторяется.

Дисциплина ИДЕНТИЧНА отбору win6 (§4.6): те же данные, тот же плацебо-контроль
(200 циркулярных сдвигов, p95), тот же критерий — «AUC > 0.5 во ВСЕХ 4 годах И
pooled-сила выше плацебо», верх по pooled-силе, максимум 6 признаков, ОДИН проход.

Запуск: cd /home/dev/trade && python3 analytics/runs/_p9w2_select.py
Выход:  analytics/runs/p4/p9w2_auc_by_year.csv + список для FEATURE_SETS в stdout
"""
from __future__ import annotations

import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

import numpy as np
import pandas as pd
from scipy.stats import mannwhitneyu

sys.path.insert(0, "/home/dev/trade/analytics")
sys.path.insert(0, "/home/dev/trade")

from feature_lab.core.pipeline import build_all_groups  # noqa: E402
from target_lab.targets.ma_cross_outcome import compute as t40  # noqa: E402
from analytics.signals.ma_cross_any import compute as cross_mask  # noqa: E402

DATA = "/home/dev/trade/user_data/data/binance/futures/ETH_USDT_USDT-4h-futures.feather"
YEARS = [2023, 2024, 2025, 2026]
N_PLACEBO = 200


def _auc(x: np.ndarray, pos: np.ndarray) -> float:
    a, b = x[pos], x[~pos]
    if len(a) < 5 or len(b) < 5:
        return float("nan")
    return float(mannwhitneyu(a, b, alternative="two-sided").statistic / (len(a) * len(b)))


def main() -> None:
    df = pd.read_feather(DATA).set_index("date")
    df = df[~df.index.duplicated(keep="first")].sort_index()
    X, _ = build_all_groups(df, ["ma_geometry", "ma_geometry_ext", "ma_cross_context"])
    y = t40(df, sl_mult=2.0, tp_mult=6.0)            # ← ЕДИНСТВЕННОЕ отличие от отбора win6
    ev = cross_mask(df) & y.notna()
    Xe, ye = X.loc[ev], y.loc[ev]
    yr = pd.Series(Xe.index.year, index=Xe.index)
    pos = (ye > 0).to_numpy()
    print(f"метка rr30: событий {len(Xe)} · прибыльных {pos.sum()} ({100 * pos.mean():.1f}%)")

    rng = np.random.default_rng(7)
    rows = []
    for feat in Xe.columns:
        r: dict = {"feature": feat}
        x_all = Xe[feat].to_numpy()
        for year in YEARS:
            m = (yr == year).to_numpy()
            p = pos[m]
            r[f"auc_{year}"] = (_auc(x_all[m], p)
                                if m.sum() >= 15 and p.sum() >= 5 and (~p).sum() >= 5 else np.nan)
        r["auc_pool"] = _auc(x_all, pos)
        shifts = rng.integers(5, len(pos) - 5, size=N_PLACEBO)
        r["placebo_p95"] = float(np.percentile(
            [abs(_auc(x_all, np.roll(pos, s)) - 0.5) for s in shifts], 95)) + 0.5
        rows.append(r)
    a = pd.DataFrame(rows)
    dev = a[[f"auc_{yy}" for yy in YEARS]].sub(0.5)
    a["win_all_years"] = dev.gt(0).all(axis=1)
    a["strong"] = (a.auc_pool.sub(0.5).abs() + 0.5) > a.placebo_p95
    a.sort_values("auc_pool", ascending=False, inplace=True)
    a.to_csv("analytics/runs/p4/p9w2_auc_by_year.csv", index=False)

    sel = a[a.win_all_years & a.strong].head(6)
    print(f"\nпрошли критерий (win все годы И сильнее плацебо): "
          f"{int((a.win_all_years & a.strong).sum())} → берём верхние 6 по pooled:")
    cols = ["feature"] + [f"auc_{yy}" for yy in YEARS] + ["auc_pool", "placebo_p95"]
    print(sel[cols].to_string(index=False, float_format=lambda v: f"{v:.3f}"))
    print("\nдля FEATURE_SETS:")
    for f in sel.feature:
        print(f'    "{f}",')


if __name__ == "__main__":
    main()
