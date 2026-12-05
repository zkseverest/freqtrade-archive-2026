"""Группа interactions: ПРЕДЗАРЕГИСТРИРОВАННЫЕ взаимодействия «энергия × структура».

Мотив (анализ трейдов 2026-07-14, дерево решений на 599 сделках Ишимоку):
эффект ATR УСЛОВЕН на choppiness — высокая вола платит в чистом тренде (WR 65%) и убивает
в пиле; в пиле платит сильный ADX (WR 72%). Маргинальный IC-отбор таких признаков не видит
(знак зависит от контекста → IC размывается к нулю) — взаимодействия нужно подавать явно.

Все компоненты — перцентильные ранги (rolling 200) → продукты шкало-стабильны между режимами.
Бинарные карманы порогов дерева (56 / 1.26% / 21) — предзарегистрированы, НЕ подгонялись
в этом модуле (источник: дерево на 2024-2026, риск in-sample признан в журнале).
"""
import numpy as np
import pandas as pd

GROUP = "interactions"

_WIN = 200  # окно перцентильного ранга


def _rank(s: pd.Series) -> pd.Series:
    return s.rolling(_WIN, min_periods=30).rank(pct=True)


def build(df: pd.DataFrame) -> pd.DataFrame:
    out = pd.DataFrame(index=df.index)
    if df.empty:
        return out

    h, l, c = df["high"], df["low"], df["close"]

    # ── базовые компоненты ──
    tr = pd.concat([h - l, (h - c.shift()).abs(), (l - c.shift()).abs()], axis=1).max(axis=1)
    atr14 = tr.rolling(14).mean()
    atr_pct = (atr14 / c) * 100.0  # ATR в % от цены

    # ADX(14) по Уайлдеру (упрощённо через EMA-сглаживание)
    up = h.diff()
    dn = -l.diff()
    plus_dm = pd.Series(np.where((up > dn) & (up > 0), up, 0.0), index=df.index)
    minus_dm = pd.Series(np.where((dn > up) & (dn > 0), dn, 0.0), index=df.index)
    atr_w = tr.ewm(alpha=1 / 14, adjust=False).mean().replace(0, np.nan)
    pdi = 100 * plus_dm.ewm(alpha=1 / 14, adjust=False).mean() / atr_w
    mdi = 100 * minus_dm.ewm(alpha=1 / 14, adjust=False).mean() / atr_w
    dx = 100 * (pdi - mdi).abs() / (pdi + mdi).replace(0, np.nan)
    adx = dx.ewm(alpha=1 / 14, adjust=False).mean()

    # choppiness(14)
    hh = h.rolling(14).max()
    ll = l.rolling(14).min()
    chop = 100 * np.log10(tr.rolling(1).sum().rolling(14).sum() / (hh - ll)) / np.log10(14)

    e50 = c.ewm(span=50, adjust=False).mean()
    e50_slope_abs = ((e50 - e50.shift(10)) / atr14).abs()

    atr_r = _rank(atr_pct)
    chop_r = _rank(chop)
    adx_n = (adx / 50.0).clip(0, 2)
    slope_r = _rank(e50_slope_abs)

    # ── непрерывные взаимодействия (ранговые продукты) ──
    out["i_energy_trend"] = atr_r * (1.0 - chop_r)   # карман 1: высокая вола × чистый тренд
    out["i_chop_adx"] = chop_r * adx_n               # карман 2: пила × сильный ADX
    out["i_atr_adx"] = atr_r * adx_n                 # энергия × направленность
    out["i_atr_chop"] = atr_r * chop_r               # анти-карман: вола в пиле (ожид. минус)
    out["i_adx_slope"] = adx_n * slope_r             # сила тренда × скорость тренда
    out["i_energy_dead"] = (1.0 - atr_r) * (1.0 - chop_r)  # тихий тренд (болото?)

    # ── бинарные карманы (пороги дерева, предзарегистрированы) ──
    out["i_pocket_trend_vol"] = ((chop <= 56.0) & (atr_pct > 1.26)).astype("float32")
    out["i_pocket_chop_adx"] = ((chop > 56.0) & (adx > 21.0)).astype("float32")
    out["i_dead_zone"] = ((chop <= 56.0) & (atr_pct <= 1.26)).astype("float32")

    # ── i2_*: волна 2 (скрин P3-B, Interactions_Research §6, 2026-07-17) ──
    # 6 кандидатов критерия B с подтверждённым знаком на контроле-2026.
    # Компоненты — из родных fl-модулей (те же формулы, что в скрине p3_screen.py).
    out = pd.concat([out, _build_i2(df)], axis=1)

    return out.replace([np.inf, -np.inf], np.nan)


def _build_i2(df: pd.DataFrame) -> pd.DataFrame:
    """Волна 2 интеракций (P3-B): CVD/OBV × нервозность/режим, Δ-нервозность, фаза месяца.

    IC (2024/2025/2026H1, маска Ишимоку, мета-таргет base):
      i2_kurtcalm_cvd   −0.069/−0.107/−0.079  CVD-давление при спокойных хвостах
      i2_dom_atrratio   +0.052/+0.066/+0.057  фаза месяца × сжатие (corr_base 0.049)
      i2_atrratio_dvov  +0.043/+0.060/+0.074  расширение × разгон нервозности (8/8 кв.)
      i2_cvd_dulcer     −0.054/−0.062/−0.127  CVD-рост при растущем стрессе
      i2_obv_ichiunc    −0.074/−0.067/−0.043  OBV-аномалия при неопределённом Ишимоку
      i2_trend_disthigh +0.040/+0.070/+0.088  чистый тренд × глубина от хая
    """
    import fl_volatility
    import fl_strategy_metrics
    import fl_regime
    import fl_microstructure
    import fl_volume
    import fl_swing_position
    import fl_ichimoku_ext
    import fl_trend

    vol = fl_volatility.build(df)
    sm = fl_strategy_metrics.build(df)
    reg = fl_regime.build(df)
    micro = fl_microstructure.build(df)
    volm = fl_volume.build(df)
    swing = fl_swing_position.build(df)
    ichx = fl_ichimoku_ext.build(df)
    trd = fl_trend.build(df)

    r_atrratio = _rank(vol["atr_ratio_100"])
    r_adx28 = _rank(trd["adx_28"])
    r_kurt = _rank(reg["ret_kurt_50"])
    r_chop28 = _rank(reg["choppiness_28"])
    r_cvd = _rank(micro["cvd_change_50"])
    r_obv = _rank(volm["obv_zscore_100"])
    r_disthigh = _rank(swing["dist_to_high_48"])
    r_ichiunc = _rank(ichx["ichi_uncertainty_18"])
    r_vov = _rank(sm["vov_168"])
    r_ulcer = _rank(sm["ulcer_168"])
    # Δ-нервозность: ранг изменения ранга за 24ч (как в скрине)
    d24_vov = _rank(r_vov - r_vov.shift(24))
    d24_ulcer = _rank(r_ulcer - r_ulcer.shift(24))
    # фаза месяца (не ранг — циклическая величина)
    if "date" in df.columns:
        dom_sin = pd.Series(
            np.sin(2 * np.pi * (pd.to_datetime(df["date"]).dt.day - 1) / 31).to_numpy(),
            index=df.index,
        )
    else:
        dom_sin = pd.Series(np.nan, index=df.index)

    i2 = pd.DataFrame(index=df.index)
    i2["i2_kurtcalm_cvd"] = (1.0 - r_kurt) * r_cvd
    i2["i2_dom_atrratio"] = dom_sin * r_atrratio
    i2["i2_atrratio_dvov"] = r_atrratio * d24_vov
    i2["i2_cvd_dulcer"] = r_cvd * d24_ulcer
    i2["i2_obv_ichiunc"] = r_obv * r_ichiunc
    i2["i2_trend_disthigh"] = (1.0 - r_chop28) * r_disthigh
    # P4b (2026-07-17): сжатие × сила тренда — мотив DT-A-инверсии
    # (скрин: inv_atr_ratio_100*adx_28, IC −0.058/−0.087/−0.028, corr_base 0.473)
    i2["i2_compression_adx"] = (1.0 - r_atrratio) * r_adx28
    # G5b (2026-07-18): «кризисный чемпион» — CVD-давление при ЗАТУХАЮЩЕЙ нервозности.
    # Скрин x|cvd_change_50*inv_d24_vov_168: IC −0.098/−0.044/−0.149 (знак минус →
    # высокое значение = плохой исход), tail-lift G1 +0.09/+0.14/**+0.30** — сильнейший
    # на обвале-2026. Формула 1:1 со скрином; инверсия знака — через context_weight_w<0.
    i2["i2_crisis_cvd"] = r_cvd * (1.0 - d24_vov)
    return i2
