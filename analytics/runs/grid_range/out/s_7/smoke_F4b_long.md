# s_7/smoke_F4b_long

Опора s_1b:0 (4h), сторона long: сделок 2022–2024 588, hold-out 2025 200, 2026 122; признаков 276 (кэш Feature Lab части 1 + метрики части 4).

## Шаг 1 — важности, цель R (качество модели на hold-out 2025: Спирмен 0.028)

| признак | MI 2022–24 | лет в топ-30 MI (из 3) | падение на hold-out при перестановке |
|---|---:|---:|---:|
| mk__br_setup | 0.2053 | 3 | +0.0439 |
| grid_geometry__reentry_lo_age | 0.0924 | 2 | +0.0205 |
| mk__corr72 | 0.1225 | 3 | +0.0090 |
| mk__btc_ret24_atr | 0.1439 | 2 | +0.0083 |
| mic__vol_imp | 0.0862 | 1 | +0.0253 |
| time__hours_to_friday_8utc | 0.1233 | 3 | +0.0029 |
| vol_rank | 0.0752 | 0 | +0.0133 |
| mic__maxabs1h_atr | 0.0628 | 0 | +0.0139 |
| momentum__cci_28 | 0.0752 | 1 | +0.0026 |
| momentum__roc_3 | 0.0876 | 2 | +0.0014 |
| mr_geometry__lower_wick_atr | 0.0481 | 1 | +0.0199 |
| grid_geometry__vol_ratio20 | 0.0747 | 1 | +0.0019 |
| grid_geometry__chop14 | 0.0524 | 1 | +0.0075 |
| mr_geometry__pierce_dc_lo_atr | 0.0551 | 0 | +0.0046 |
| volatility__realized_vol_60 | 0.0568 | 0 | +0.0041 |
| regime_ext__vol_of_vol_50 | 0.0437 | 0 | +0.0188 |
| momentum__roc_10 | 0.0532 | 1 | +0.0025 |
| grid_geometry__va_width_atr | 0.0701 | 1 | +0.0010 |
| microstructure__lower_wick_ratio | 0.0380 | 1 | +0.0174 |
| time__hour_sin | 0.0404 | 0 | +0.0176 |

## Шаг 1 — важности, цель stop_f (качество модели на hold-out 2025: AUC nan)

| признак | MI 2022–24 | лет в топ-30 MI (из 3) | падение на hold-out при перестановке |
|---|---:|---:|---:|
| changepoint__cusum_gap_fast_slow | 0.0038 | 1 | +nan |
| changepoint__cusum_h12_asym | 0.0000 | 1 | +nan |
| changepoint__cusum_h12_bars_since | 0.0003 | 1 | +nan |
| changepoint__cusum_h12_fill | 0.0015 | 1 | +nan |
| changepoint__cusum_h12_flips | 0.0000 | 1 | +nan |
| changepoint__cusum_h12_net | 0.0009 | 1 | +nan |
| changepoint__cusum_h12_rate | 0.0082 | 2 | +nan |
| changepoint__cusum_h12_ratio | 0.0000 | 1 | +nan |
| changepoint__cusum_h12_run | 0.0000 | 1 | +nan |
| changepoint__cusum_h3_asym | 0.0000 | 1 | +nan |
| changepoint__cusum_h3_bars_since | 0.0009 | 1 | +nan |
| changepoint__cusum_h3_fill | 0.0002 | 1 | +nan |
| changepoint__cusum_h3_flips | 0.0025 | 2 | +nan |
| changepoint__cusum_h3_net | 0.0004 | 1 | +nan |
| changepoint__cusum_h3_rate | 0.0061 | 1 | +nan |
| changepoint__cusum_h3_ratio | 0.0043 | 1 | +nan |
| changepoint__cusum_h3_run | 0.0045 | 2 | +nan |
| changepoint__cusum_h6_asym | 0.0000 | 1 | +nan |
| changepoint__cusum_h6_bars_since | 0.0000 | 1 | +nan |
| changepoint__cusum_h6_fill | 0.0000 | 1 | +nan |

## Шаг 1 — важности, цель mfe (качество модели на hold-out 2025: Спирмен 0.079)

| признак | MI 2022–24 | лет в топ-30 MI (из 3) | падение на hold-out при перестановке |
|---|---:|---:|---:|
| time__hours_to_friday_8utc | 0.1070 | 3 | +0.0299 |
| mk__corr72 | 0.1535 | 3 | +0.0061 |
| mk__eth_ret24_atr | 0.0998 | 2 | +0.0106 |
| time__dom_cos | 0.0649 | 2 | +0.0168 |
| trend__dmn_14 | 0.0679 | 2 | +0.0040 |
| mk__br_setup | 0.1451 | 2 | +0.0025 |
| regime_ext__ribbon_pct_365d | 0.0580 | 1 | +0.0104 |
| volatility__gk_vol_30 | 0.0553 | 0 | +0.0168 |
| mk__corr_spike | 0.1207 | 2 | +0.0017 |
| volatility__parkinson_30 | 0.0637 | 0 | +0.0035 |
| mk__stops24_x | 0.0913 | 1 | +0.0017 |
| grid_geometry__reentry_up_age | 0.0654 | 0 | +0.0027 |
| changepoint__cusum_x_vol | 0.0548 | 0 | +0.0054 |
| momentum__stoch_d_14 | 0.0451 | 1 | +0.0103 |
| trend__macd_hist | 0.0745 | 1 | +0.0012 |
| regime_ext__vol_of_vol_50 | 0.0412 | 1 | +0.0263 |
| htf__1d_ret1_atr | 0.0519 | 0 | +0.0036 |
| regime_ext__tscan_t_48 | 0.0618 | 2 | +0.0012 |
| dev_atr | 0.0583 | 0 | +0.0024 |
| mr_geometry__pctb_20 | 0.0472 | 0 | +0.0047 |

## Шаг 1 — важности, цель brk48 (качество модели на hold-out 2025: AUC 0.878)

| признак | MI 2022–24 | лет в топ-30 MI (из 3) | падение на hold-out при перестановке |
|---|---:|---:|---:|
| mk__corr72 | 0.2082 | 3 | +0.0061 |
| mk__br_setup | 0.1585 | 3 | +0.0045 |
| va_w | 0.1462 | 2 | +0.0739 |
| grid_geometry__vhf28 | 0.1059 | 2 | +0.0041 |
| mr_geometry__er20 | 0.0920 | 1 | +0.0103 |
| mr_geometry__pierce_bb_up_atr | 0.1008 | 2 | +0.0027 |
| trend__dmn_28 | 0.0948 | 2 | +0.0023 |
| mk__btc_ret24_atr | 0.1804 | 3 | +0.0011 |
| mr_geometry__dc20_width_atr | 0.1204 | 1 | +0.0018 |
| vol_edge | 0.0756 | 0 | +0.0078 |
| changepoint__cusum_h12_bars_since | 0.0745 | 1 | +0.0048 |
| time__dow_sin | 0.0756 | 1 | +0.0043 |
| trend__ema_dist_200 | 0.0917 | 2 | +0.0018 |
| trend__ema_dist_20 | 0.0905 | 1 | +0.0022 |
| grid_geometry__pierce_bb_up_atr | 0.1008 | 2 | +0.0010 |
| volatility__bb_width_20 | 0.0767 | 0 | +0.0025 |
| trend__adx_28 | 0.0695 | 0 | +0.0031 |
| microstructure__cvd_rel_20 | 0.0839 | 0 | +0.0015 |
| volatility__expansion_age_96 | 0.0634 | 1 | +0.0028 |
| mk__ret24_mean | 0.1863 | 3 | +0.0003 |

## Шаг 2 — интеракции (цель R; топ-8: time__hours_to_friday_8utc, mk__br_setup, momentum__cci_28, mk__corr72, changepoint__cusum_h12_bars_since, mk__btc_ret24_atr, changepoint__cusum_obv_bars_since, regime_ext__vol_of_vol_50)

Деревья глубины 2 (пары) и 3 (тройки из топ-6), лист ≥ 150 сделок обучения; всего листьев 55; контроль — p95 PF ср листьев на перемешанной цели (медиана по 5 розыгрышам) = **8.11**. Опора: PF 6.00 / 3.92 / 2.01 (2022–24), 2025 4.61, 2026 0.42.

| правило (лист) | N обуч. | PF 22 / 23 / 24 | ср / мин | 2025 (N) | 2026 | PF 10 / 26 | ориент. | выше контроля |
|---|---:|---|---|---|---|---|---|---|
| mk__br_setup > 0.116 И regime_ext__vol_of_vol_50 <= 0.05386 | 233 | inf / inf / 10.97 | 10.00 / 10.97 | 5.48 (83) | 0.32 | 25.96 / 21.82 | ✓ | ✓ |
| mk__corr72 > 0.767 | 150 | 64.07 / 1185.88 / 8.14 | 9.38 / 8.14 | 70.37 (70) | nan | 26.53 / 11.20 | ✓ | ✓ |
| mk__btc_ret24_atr <= -0.5682 И mk__corr72 > 0.7622 | 153 | 64.07 / 1429.24 / 7.91 | 9.30 / 7.91 | 65.80 (61) | nan | 26.75 / 11.19 | ✓ | ✓ |
| mk__br_setup > 0.116 И mk__corr72 > 0.7158 | 179 | 67.10 / 1410.81 / 7.90 | 9.30 / 7.90 | 104.34 (110) | nan | 17.34 / 14.60 | ✓ | ✓ |
| mk__br_setup > 0.116 И mk__btc_ret24_atr > -1.338 | 199 | 55.52 / 58.80 / 7.61 | 9.20 / 7.61 | 4.33 (60) | 0.06 | 9.93 / 21.38 | ✓ | ✓ |
| mk__btc_ret24_atr <= -0.5682 И regime_ext__vol_of_vol_50 <= 0.05483 | 283 | 112.86 / 7.11 / 11.37 | 9.04 / 7.11 | 4.37 (103) | 0.37 | 19.13 / 15.42 | ✓ | ✓ |
| regime_ext__vol_of_vol_50 <= 0.05979 И changepoint__cusum_obv_bars_since > 2.441 | 244 | 21.38 / 7.38 / 9.23 | 8.87 / 7.38 | 2.32 (71) | 0.39 | 10.87 / 11.09 | ✓ | ✓ |
| mk__br_setup > 0.116 И time__hours_to_friday_8utc <= 86 | 220 | 11.42 / 3530.15 / 6.24 | 8.75 / 6.24 | 3.89 (78) | 0.12 | 22.03 / 7.78 | ✓ | ✓ |
| changepoint__cusum_obv_bars_since > 1.498 И time__hours_to_friday_8utc <= 78 | 200 | 19.68 / 8.58 / 7.65 | 8.74 / 7.65 | 1.69 (79) | 0.17 | 8.51 / 11.06 | ✓ | ✓ |
| mk__br_setup > 0.116 И changepoint__cusum_h12_bars_since <= 3.839 | 230 | 20.28 / 101.31 / 5.70 | 8.57 / 5.70 | 62.34 (89) | 0.30 | 11.07 / 9.16 | ✓ | ✓ |
| mk__btc_ret24_atr <= -0.5682 И mk__btc_ret24_atr > -1.321 | 166 | 7.75 / 7.51 / 20.45 | 8.42 / 7.51 | 1.40 (52) | 0.13 | 23.12 / 7.60 | ✓ | ✓ |
| mk__br_setup > 0.116 И changepoint__cusum_obv_bars_since > 1.701 | 233 | 96.49 / 42.34 / 5.04 | 8.35 / 5.04 | 7.18 (78) | 0.27 | 188.65 / 7.19 | ✓ | ✓ |
| changepoint__cusum_obv_bars_since > 1.498 И momentum__cci_28 <= -42.57 | 230 | 20.14 / 15.43 / 4.88 | 8.29 / 4.88 | 2.71 (85) | 0.16 | 16.87 / 6.93 | ✓ | ✓ |
| momentum__cci_28 <= -30.74 И momentum__cci_28 > -108.8 | 213 | 47.92 / 13.19 / 4.71 | 8.24 / 4.71 | 3.11 (73) | 0.19 | 7.26 / 12.97 | ✓ | ✓ |
| mk__btc_ret24_atr <= -0.5682 И changepoint__cusum_obv_bars_since > 1.498 | 258 | 9.59 / 9.11 / 5.99 | 8.23 / 5.99 | 2.49 (86) | 0.33 | 37.30 / 5.36 | ✓ | ✓ |
| mk__br_setup > 0.116 И momentum__cci_28 > -110 | 227 | 97.70 / 57.70 / 4.04 | 8.01 / 4.04 | 35.52 (76) | 0.52 | 100.69 / 7.27 | ✓ | ✗ |
| time__hours_to_friday_8utc <= 110 И changepoint__cusum_h12_bars_since <= 3.257 | 186 | 18.21 / 3.58 / 16.31 | 7.86 / 3.58 | 42.53 (77) | 0.41 | 10.35 / 13.32 | ✓ | ✗ |
| changepoint__cusum_obv_bars_since > 1.498 И changepoint__cusum_h12_bars_since <= 3.676 | 160 | inf / 3.01 / 10.31 | 7.67 / 3.01 | 6.22 (57) | 0.31 | 9.91 / 10.23 | ✓ | ✗ |
| mk__br_setup > 0.116 И time__hours_to_friday_8utc > 86 | 163 | 15.49 / 11.45 / 2.75 | 7.58 / 2.75 | inf (68) | 8.48 | 6.55 / 3.83 | ✓ | ✗ |
| regime_ext__vol_of_vol_50 <= 0.05979 И momentum__cci_28 <= -46.17 | 270 | 20.07 / 21.95 / 2.66 | 7.55 / 2.66 | 6.72 (104) | 0.22 | 7.21 / 4.20 | ✓ | ✗ |
| regime_ext__vol_of_vol_50 <= 0.05979 И time__hours_to_friday_8utc <= 82 | 232 | 17.89 / 39.15 / 2.24 | 7.41 / 2.24 | 2.13 (86) | 0.20 | 5.27 / 4.15 | ✓ | ✗ |
| mk__br_setup > 0.116 И changepoint__cusum_h12_bars_since > 3.839 | 153 | 6.04 / 14.26 / 2.55 | 6.20 / 2.55 | 4.37 (57) | 0.59 | 12.48 / 2.74 | ✓ | ✗ |
| mk__br_setup > 0.116 И mk__btc_ret24_atr <= -1.338 | 184 | 4.34 / 23.25 / 3.14 | 5.82 / 3.14 | 40.15 (86) | 11.11 | 13.53 / 2.99 | ✓ | ✗ |
| mk__br_setup > 0.116 И momentum__cci_28 <= -110 | 156 | 2.18 / 19.01 / 4.06 | 5.41 / 2.18 | 8.88 (70) | 0.19 | 4.86 / 3.95 | ✓ | ✗ |
| regime_ext__vol_of_vol_50 <= 0.05979 И changepoint__cusum_h12_bars_since <= 4.151 | 265 | 43.28 / 2.65 / 3.10 | 5.25 / 2.65 | 15.85 (95) | 0.41 | 10.86 / 3.82 | ✓ | ✗ |

Листьев с ориентирами И выше контроля И PF 2025 > 1: **15** из 55.
