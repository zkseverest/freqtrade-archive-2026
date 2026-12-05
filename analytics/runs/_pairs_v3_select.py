"""
V3 мульти-парного исследования MACross — отбор устойчивости признаков методом win6
(журнал MACross_MultiPair_Research.md §2 V3; процедура 1:1 с ETH Ч2 §4.6/§4.13,
переносится ПРОЦЕДУРА, не составы — Ч2 §6 шаг 2).

Для каждой (пара × крест × выбранная в V2 метка):
  события = бары пересечения; per-year AUC разделения прибыльных/убыточных ПО МЕТКЕ V2 +
  циркулярное плацебо (200 сдвигов, p95). Критерий: AUC>0.5 во ВСЕХ годах с данными И
  pooled-сила выше плацебо; верх по pooled, максимум 6. ОДИН проход, критерий не ослаблять.
  «Набора нет» — легальный ответ → структурные наборы (Ч2 §4.13).

Вход:  analytics/runs/macross_pairs_v3/labels.json — {key: {pair, short, long, sl, tp, h}}
Выход: analytics/runs/macross_pairs_v3/<key>_auc_by_year.csv + сводка в stdout

Запуск: cd /home/dev/trade && python3 analytics/runs/_pairs_v3_select.py
"""
from __future__ import annotations

import json
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

import numpy as np
import pandas as pd
from scipy.stats import mannwhitneyu

sys.path.insert(0, "/home/dev/trade/analytics")
sys.path.insert(0, "/home/dev/trade")

from signals import _ma_cross_core as core                    # noqa: E402
from feature_lab.core.pipeline import build_all_groups        # noqa: E402
from target_lab.targets.ma_cross_outcome import compute as t40  # noqa: E402

# ⚠️ единственный источник данных — user-data-ai (Ч2 §4.4, §5.0 журнала пула)
DATA_DIR = Path("/home/dev/trade/user-data-ai/data/binance/futures")
OUT_DIR = Path("/home/dev/trade/analytics/runs/macross_pairs_v3")
N_PLACEBO = 200


def _auc(x: np.ndarray, pos: np.ndarray) -> float:
    """AUC Манна-Уитни; NaN при малых классах."""
    a, b = x[pos], x[~pos]
    if len(a) < 5 or len(b) < 5:
        return float("nan")
    return float(mannwhitneyu(a, b, alternative="two-sided").statistic / (len(a) * len(b)))


def _set_primary(short: int, long: int) -> None:
    """
    Мутировать PRIMARY во ВСЕХ загруженных копиях модуля ядра.

    ⚠️ Ядро существует под ДВУМЯ путями импорта: `signals._ma_cross_core` (его читают
    фичи feature_lab) и `analytics.signals._ma_cross_core` (его читает таргет
    ma_cross_outcome). Это разные объекты модуля — мутация только одного даёт фичи
    одного креста и метку другого (найдено 2026-08-18: у e5/20-пар «прибыльных» 1–4%
    при WR бэктеста ~35%; у e10/50 совпадает с дефолтом — не проявлялось).
    """
    import importlib
    for name in ("signals._ma_cross_core", "analytics.signals._ma_cross_core"):
        m = importlib.import_module(name)
        m.PRIMARY["short"], m.PRIMARY["long"], m.PRIMARY["kind"] = short, long, "ema"


def select_for(key: str, spec: dict) -> None:
    """Полный win6-проход для одной (пара × крест × метка)."""
    _set_primary(int(spec["short"]), int(spec["long"]))

    df = pd.read_feather(DATA_DIR / f"{spec['pair']}_USDT_USDT-4h-futures.feather")
    df = df.set_index("date")
    df = df[~df.index.duplicated(keep="first")].sort_index()

    X, _ = build_all_groups(df, ["ma_geometry", "ma_geometry_ext", "ma_cross_context"])
    y = t40(df, horizon=int(spec["h"]), sl_mult=float(spec["sl"]), tp_mult=float(spec["tp"]))
    ev = (core.cross_mask(df, int(spec["short"]), int(spec["long"]), "ema")
          & y.notna() & (X.index.year >= 2023))
    Xe, ye = X.loc[ev], y.loc[ev]
    yr = pd.Series(Xe.index.year, index=Xe.index)
    pos = (ye > 0).to_numpy()
    years = [int(v) for v in sorted(yr.unique())]
    print(f"\n── {key}: метка sl{spec['sl']}/tp{spec['tp']}×{spec['h']} · событий {len(Xe)} "
          f"· прибыльных {pos.sum()} ({100 * pos.mean():.1f}%) · годы {years}")

    rng = np.random.default_rng(7)
    rows: list[dict] = []
    for feat in Xe.columns:
        r: dict = {"feature": feat}
        x_all = Xe[feat].to_numpy()
        for year in years:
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
    auc_cols = [f"auc_{yy}" for yy in years]
    valid_years = [c for c in auc_cols if a[c].notna().any()]
    dev = a[valid_years].sub(0.5)
    # «один знак во всех годах»: только по годам, где AUC вычислим для признака
    a["win_all_years"] = dev.gt(0).where(a[valid_years].notna()).all(axis=1, skipna=False).fillna(
        dev.gt(0).all(axis=1))
    a["n_valid_years"] = a[valid_years].notna().sum(axis=1)
    a["strong"] = (a.auc_pool.sub(0.5).abs() + 0.5) > a.placebo_p95
    a.sort_values("auc_pool", ascending=False, inplace=True)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    a.to_csv(OUT_DIR / f"{key}_auc_by_year.csv", index=False)

    ok = a[a.win_all_years & a.strong & (a.n_valid_years >= min(3, len(valid_years)))]
    print(f"прошли критерий: {len(ok)} → верхние 6 по pooled:")
    if len(ok):
        cols = ["feature"] + valid_years + ["auc_pool", "placebo_p95"]
        print(ok.head(6)[cols].to_string(index=False, float_format=lambda v: f"{v:.3f}"))
    else:
        print("НАБОРА НЕТ (легальный ответ — работать структурными наборами, Ч2 §4.13)")


def main() -> None:
    labels = json.loads((OUT_DIR / "labels.json").read_text())
    for key, spec in labels.items():
        select_for(key, spec)


if __name__ == "__main__":
    main()
