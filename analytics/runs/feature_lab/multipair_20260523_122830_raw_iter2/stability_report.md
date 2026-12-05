# Multipair Feature Stability Report

- Index: `runs/feature_lab/multipair_20260523_122830_raw_iter2/index.json`
- Пар в анализе: **36**

## Сводка классов

- 🟢 **STABLE_BOTH** (топ в long И short в ≥30% пар, согласованные знаки): **4**
- 🟢 **WEAK_STABLE** (топ в обоих в 20-30%): **12**
- 🟡 **LONG_ONLY** (топ в long ≥35%, short <20%): **1**
- 🟡 **SHORT_ONLY** (топ в short ≥35%, long <20%): **3**
- 🔴 **ADVERSARIAL_DIR** (топ в обоих но с противоположными знаками): **0**
- 🔴 **STAGE1_TRAP** (топ в no_mask ≥45%, в обоих направлениях <30%): **7**
- ⚪ **NOISE** (нестабильно): **183**

## Полная таблица

| Feature | Class | S1 rate | Long rate | Short rate | L avg perm | S avg perm | L pos% | S pos% |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `returns__autocorr_1_50` | LONG_ONLY | 31% | 28% | 14% | 0.01766 | 0.01532 | 100% | 100% |
| `volume__cmf_50` | NOISE | 8% | 14% | 19% | 0.00600 | 0.02033 | 100% | 100% |
| `ichimoku__tk_spread` | NOISE | 22% | 14% | 8% | 0.01901 | 0.01697 | 100% | 100% |
| `ichimoku__cloud_thickness` | NOISE | 8% | 19% | 14% | 0.01400 | 0.00931 | 100% | 100% |
| `regime__hurst_50` | NOISE | 14% | 22% | 14% | 0.00794 | 0.01168 | 100% | 100% |
| `microstructure__cvd_change_20` | NOISE | 11% | 11% | 19% | 0.00549 | 0.01765 | 100% | 100% |
| `ichimoku__chikou_dist` | NOISE | 3% | 11% | 14% | 0.00995 | 0.01688 | 100% | 100% |
| `macd_extended__price_macd_corr_20` | NOISE | 6% | 14% | 19% | 0.00995 | 0.01005 | 100% | 100% |
| `regime__choppiness_14` | NOISE | 14% | 17% | 6% | 0.01491 | 0.01450 | 100% | 100% |
| `returns__logret_lag_8` | NOISE | 3% | 17% | 6% | 0.01124 | 0.01606 | 100% | 100% |
| `returns__cum_ret_5` | NOISE | 0% | 6% | 19% | 0.00969 | 0.01403 | 100% | 100% |
| `macd_extended__bars_since_macd_zero_cross` | NOISE | 3% | 19% | 11% | 0.01235 | 0.00682 | 100% | 100% |
| `volume__obv_change_50` | NOISE | 36% | 8% | 17% | 0.01525 | 0.00775 | 100% | 100% |
| `volume__vol_ratio_20` | NOISE | 6% | 8% | 11% | 0.02446 | 0.00395 | 100% | 100% |
| `trend__dmn_28` | NOISE | 3% | 17% | 11% | 0.01299 | 0.00681 | 100% | 100% |
| `sequence_patterns__inside_bar_density_20` | NOISE | 11% | 14% | 11% | 0.01119 | 0.01077 | 100% | 100% |
| `multi_timeframe__1d_vs_1h_atr_ratio` | NOISE | 22% | 19% | 14% | 0.00998 | 0.00588 | 100% | 100% |
| `time__dow_sin` | NOISE | 25% | 6% | 17% | 0.00932 | 0.01409 | 100% | 100% |
| `regime__vol_regime` | NOISE | 33% | 14% | 11% | 0.01012 | 0.01068 | 100% | 100% |
| `microstructure__cvd_change_50` | NOISE | 25% | 14% | 11% | 0.00715 | 0.01361 | 100% | 100% |
| `volatility__realized_vol_30` | NOISE | 17% | 17% | 14% | 0.01080 | 0.00604 | 100% | 100% |
| `swing_position__dist_to_high_24` | NOISE | 0% | 11% | 19% | 0.00957 | 0.00698 | 100% | 100% |
| `returns__zscore_20` | NOISE | 0% | 11% | 11% | 0.00769 | 0.01414 | 100% | 100% |
| `volatility__bb_width_20` | NOISE | 17% | 17% | 11% | 0.00988 | 0.00751 | 100% | 100% |
| `swing_position__swing_pos_120` | NOISE | 17% | 6% | 8% | 0.00919 | 0.02473 | 100% | 100% |
| `momentum__stoch_d_9` | NOISE | 6% | 11% | 11% | 0.00933 | 0.01171 | 100% | 100% |
| `returns__ret_lag_13` | NOISE | 0% | 17% | 8% | 0.00917 | 0.00936 | 100% | 100% |
| `volume__mfi_14` | NOISE | 8% | 14% | 17% | 0.01114 | 0.00329 | 100% | 100% |
| `sequence_patterns__range_expansion_5_20` | NOISE | 17% | 14% | 6% | 0.01372 | 0.00854 | 100% | 100% |
| `macd_extended__hist_energy_20` | NOISE | 19% | 8% | 19% | 0.00693 | 0.00852 | 100% | 100% |
| `returns__cum_ret_50` | NOISE | 14% | 11% | 3% | 0.00474 | 0.02397 | 100% | 100% |
| `swing_position__dist_to_high_48` | NOISE | 0% | 11% | 19% | 0.00535 | 0.00744 | 100% | 100% |
| `returns__logret_lag_3` | NOISE | 3% | 6% | 8% | 0.00490 | 0.02306 | 100% | 100% |
| `microstructure__open_position` | NOISE | 0% | 14% | 6% | 0.00906 | 0.01067 | 100% | 100% |
| `macd_extended__hist_acceleration` | NOISE | 0% | 17% | 8% | 0.00848 | 0.00674 | 100% | 100% |
| `volume__vol_zscore_50` | NOISE | 6% | 14% | 3% | 0.00920 | 0.01336 | 100% | 100% |
| `swing_position__swing_pos_240` | NOISE | 17% | 17% | 11% | 0.00791 | 0.00549 | 100% | 100% |
| `sequence_patterns__dir_signature_8` | NOISE | 0% | 14% | 8% | 0.01013 | 0.00641 | 100% | 100% |
| `returns__logret_lag_5` | NOISE | 6% | 6% | 8% | 0.01733 | 0.00907 | 100% | 100% |
| `regime__trend_strength_100` | NOISE | 39% | 19% | 8% | 0.00249 | 0.01070 | 100% | 100% |
| `returns__cum_ret_3` | NOISE | 0% | 8% | 8% | 0.00853 | 0.01338 | 100% | 100% |
| `swing_position__swing_pos_48` | NOISE | 17% | 8% | 17% | 0.00381 | 0.01046 | 100% | 100% |
| `regime__choppiness_28` | NOISE | 28% | 11% | 14% | 0.00380 | 0.01020 | 100% | 100% |
| `time__dom_cos` | NOISE | 28% | 11% | 14% | 0.00673 | 0.00722 | 100% | 100% |
| `sequence_patterns__range_expansion_10_50` | NOISE | 19% | 17% | 8% | 0.01116 | 0.00267 | 100% | 100% |
| `swing_position__dist_to_high_120` | NOISE | 8% | 14% | 19% | 0.00382 | 0.00636 | 100% | 100% |
| `momentum__stoch_d_14` | NOISE | 0% | 8% | 14% | 0.00921 | 0.00594 | 100% | 100% |
| `ichimoku__senkou_a_vs_b` | NOISE | 11% | 6% | 8% | 0.01928 | 0.00492 | 100% | 100% |
| `ichimoku__chikou_vs_cloud_bot_26` | NOISE | 0% | 6% | 11% | 0.01197 | 0.00814 | 100% | 100% |
| `microstructure__cvd_rel_20` | NOISE | 0% | 14% | 3% | 0.01236 | 0.00721 | 100% | 100% |
| `volume__eom_14` | NOISE | 8% | 6% | 14% | 0.01014 | 0.00647 | 100% | 100% |
| `microstructure__close_position` | NOISE | 0% | 6% | 14% | 0.00313 | 0.01344 | 100% | 100% |
| `volume__mfi_28` | NOISE | 3% | 14% | 6% | 0.00710 | 0.00921 | 100% | 100% |
| `trend__macd_hist` | NOISE | 8% | 6% | 3% | 0.00642 | 0.03130 | 100% | 100% |
| `momentum__roc_20` | NOISE | 0% | 6% | 11% | 0.01014 | 0.00851 | 100% | 100% |
| `regime__trend_strength_50` | NOISE | 28% | 22% | 6% | 0.00563 | 0.00536 | 100% | 100% |
| `returns__ret_lag_5` | NOISE | 0% | 11% | 3% | 0.01029 | 0.01162 | 100% | 100% |
| `volume__vol_ratio_100` | NOISE | 0% | 3% | 6% | 0.00811 | 0.02827 | 100% | 100% |
| `trend__adx_28` | NOISE | 28% | 14% | 11% | 0.00366 | 0.00823 | 100% | 100% |
| `swing_position__dist_to_low_120` | NOISE | 8% | 8% | 8% | 0.00446 | 0.01289 | 100% | 100% |
| `volatility__atr_7` | NOISE | 0% | 8% | 19% | 0.00379 | 0.00646 | 100% | 100% |
| `ichimoku__price_to_cloud_bot` | NOISE | 3% | 17% | 3% | 0.00738 | 0.00713 | 100% | 100% |
| `sequence_patterns__trend_structure_20` | NOISE | 3% | 11% | 8% | 0.00410 | 0.01002 | 100% | 100% |
| `swing_position__dist_to_low_12` | NOISE | 0% | 14% | 6% | 0.00282 | 0.01108 | 100% | 100% |
| `momentum__cci_28` | NOISE | 25% | 11% | 8% | 0.00547 | 0.00822 | 100% | 100% |
| `sequence_patterns__close_pos_in_3_range` | NOISE | 0% | 11% | 11% | 0.00882 | 0.00309 | 100% | 100% |
| `momentum__roc_10` | NOISE | 6% | 6% | 11% | 0.00545 | 0.01006 | 100% | 100% |
| `ichimoku__chikou_vs_cloud_top_26` | NOISE | 8% | 8% | 6% | 0.00391 | 0.01466 | 100% | 100% |
| `swing_position__dist_to_low_240` | NOISE | 17% | 17% | 6% | 0.00638 | 0.00509 | 100% | 100% |
| `momentum__willr_14` | NOISE | 3% | 14% | 8% | 0.00639 | 0.00505 | 100% | 67% |
| `sequence_patterns__outside_bar_density_20` | NOISE | 8% | 14% | 6% | 0.00906 | 0.00380 | 100% | 100% |
| `swing_position__dist_to_high_240` | NOISE | 14% | 8% | 19% | 0.00589 | 0.00311 | 67% | 100% |
| `volatility__gk_vol_10` | NOISE | 6% | 6% | 6% | 0.01165 | 0.00965 | 100% | 100% |
| `microstructure__true_range_rel` | NOISE | 0% | 8% | 14% | 0.00424 | 0.00610 | 100% | 100% |
| `returns__ret_lag_3` | NOISE | 6% | 8% | 3% | 0.00944 | 0.01010 | 100% | 100% |
| `volume__vol_zscore_100` | NOISE | 8% | 3% | 14% | 0.00437 | 0.00857 | 100% | 100% |
| `momentum__rsi_28` | NOISE | 6% | 8% | 8% | 0.00338 | 0.00933 | 100% | 100% |
| `time__hour_sin` | NOISE | 11% | 14% | 14% | 0.00327 | 0.00411 | 100% | 100% |
| `sequence_patterns__trend_structure_5` | NOISE | 0% | 11% | 8% | 0.00267 | 0.00760 | 100% | 100% |
| `swing_position__dist_to_low_8` | NOISE | 0% | 8% | 11% | 0.00324 | 0.00696 | 100% | 100% |
| `time__is_sunday` | NOISE | 0% | 8% | 8% | 0.00459 | 0.00718 | 100% | 100% |
| `sequence_patterns__dir_signature_4` | NOISE | 3% | 8% | 14% | 0.00541 | 0.00311 | 100% | 100% |
| `trend__dmp_28` | NOISE | 0% | 6% | 6% | 0.00702 | 0.00986 | 100% | 100% |
| `volume__vol_ratio_50` | NOISE | 0% | 8% | 6% | 0.00649 | 0.00632 | 100% | 100% |
| `trend__macd` | NOISE | 14% | 17% | 11% | 0.00322 | 0.00276 | 100% | 100% |
| `trend__adx_14` | NOISE | 17% | 6% | 3% | 0.01224 | 0.00760 | 100% | 100% |
| `time__hour_cos` | NOISE | 14% | 11% | 3% | 0.00589 | 0.00585 | 100% | 100% |
| `sequence_patterns__same_dir_count_8` | NOISE | 6% | 11% | 3% | 0.00349 | 0.00810 | 100% | 100% |
| `multi_timeframe__4h_trend` | NOISE | 8% | 8% | 3% | 0.00530 | 0.00911 | 100% | 100% |
| `volatility__gk_vol_30` | NOISE | 14% | 6% | 14% | 0.00273 | 0.00549 | 100% | 100% |
| `swing_position__dist_to_high_16` | NOISE | 0% | 3% | 11% | 0.00218 | 0.00932 | 100% | 100% |
| `sequence_patterns__ll_count_10` | NOISE | 3% | 8% | 17% | 0.00212 | 0.00419 | 100% | 83% |
| `momentum__willr_28` | NOISE | 0% | 8% | 11% | 0.00256 | 0.00553 | 100% | 100% |
| `volatility__atr_28` | NOISE | 11% | 14% | 3% | 0.00469 | 0.00466 | 100% | 100% |
| `returns__ret_lag_8` | NOISE | 3% | 3% | 6% | 0.00663 | 0.01201 | 100% | 100% |
| `sequence_patterns__hl_count_5` | NOISE | 3% | 8% | 8% | 0.00407 | 0.00520 | 100% | 100% |
| `multi_timeframe__4h_ema_dist_50` | NOISE | 0% | 11% | 3% | 0.00821 | 0.00272 | 100% | 100% |
| `momentum__rsi_50` | NOISE | 6% | 17% | 8% | 0.00409 | 0.00199 | 100% | 100% |
| `macd_extended__divergence_5` | NOISE | 8% | 17% | 6% | 0.00238 | 0.00441 | 100% | 50% |
| `ichimoku__price_to_cloud_top` | NOISE | 8% | 11% | 6% | 0.00375 | 0.00510 | 100% | 100% |
| `trend__ema_spread_50_200` | NOISE | 39% | 14% | 11% | 0.00284 | 0.00276 | 100% | 75% |
| `returns__ret_lag_2` | NOISE | 0% | 0% | 14% | 0.00000 | 0.00996 | 0% | 100% |
| `microstructure__gap_filled` | NOISE | 0% | 6% | 11% | 0.00554 | 0.00275 | 100% | 100% |
| `trend__dmn_14` | NOISE | 3% | 6% | 8% | 0.00781 | 0.00204 | 100% | 100% |
| `ichimoku__price_vs_tenkan` | NOISE | 0% | 8% | 3% | 0.00782 | 0.00450 | 100% | 100% |
| `macd_extended__price_macd_corr_10` | NOISE | 3% | 6% | 6% | 0.00395 | 0.00733 | 100% | 100% |
| `sequence_patterns__inside_bar_density_10` | NOISE | 6% | 14% | 8% | 0.00240 | 0.00315 | 100% | 100% |
| `sequence_patterns__outside_bar_density_10` | NOISE | 3% | 6% | 14% | 0.00455 | 0.00157 | 100% | 100% |
| `regime__trend_strength_20` | NOISE | 11% | 11% | 3% | 0.00335 | 0.00512 | 100% | 100% |
| `swing_position__dist_to_low_48` | NOISE | 3% | 3% | 6% | 0.00876 | 0.00488 | 100% | 100% |
| `returns__logret_lag_2` | NOISE | 0% | 14% | 0% | 0.00800 | 0.00000 | 100% | 0% |
| `time__dow_cos` | NOISE | 6% | 3% | 17% | 0.00086 | 0.00481 | 100% | 100% |
| `microstructure__vwap_dist_24` | NOISE | 3% | 3% | 8% | 0.00346 | 0.00629 | 100% | 100% |
| `returns__ret_lag_1` | NOISE | 0% | 0% | 14% | 0.00000 | 0.00778 | 0% | 100% |
| `trend__ema_dist_50` | NOISE | 0% | 3% | 8% | 0.00252 | 0.00709 | 100% | 100% |
| `macd_extended__macd_zscore_50` | NOISE | 19% | 11% | 8% | 0.00237 | 0.00283 | 75% | 100% |
| `returns__zscore_100` | NOISE | 6% | 11% | 6% | 0.00190 | 0.00403 | 100% | 100% |
| `sequence_patterns__same_dir_count_3` | NOISE | 0% | 14% | 11% | 0.00163 | 0.00226 | 80% | 100% |
| `time__is_us` | NOISE | 8% | 11% | 8% | 0.00144 | 0.00343 | 75% | 100% |
| `sequence_patterns__close_pos_in_5_range` | NOISE | 0% | 3% | 8% | 0.00294 | 0.00556 | 100% | 100% |
| `sequence_patterns__is_nr4` | NOISE | 0% | 8% | 8% | 0.00090 | 0.00433 | 33% | 100% |
| `sequence_patterns__same_dir_count_5` | NOISE | 3% | 8% | 3% | 0.00711 | 0.00068 | 100% | 100% |
| `macd_extended__signal_zscore_50` | NOISE | 25% | 3% | 11% | 0.00320 | 0.00299 | 100% | 100% |
| `macd_extended__hist_persistence` | NOISE | 0% | 6% | 6% | 0.00569 | 0.00200 | 100% | 100% |
| `momentum__rsi_14` | NOISE | 0% | 3% | 6% | 0.00547 | 0.00474 | 100% | 100% |
| `sequence_patterns__ll_count_20` | NOISE | 0% | 8% | 3% | 0.00373 | 0.00387 | 100% | 100% |
| `time__is_overlap_eu_us` | NOISE | 0% | 6% | 14% | 0.00205 | 0.00221 | 100% | 100% |
| `sequence_patterns__is_wr4` | NOISE | 3% | 14% | 6% | 0.00235 | 0.00160 | 100% | 100% |
| `time__is_europe` | NOISE | 8% | 3% | 14% | 0.00254 | 0.00203 | 100% | 100% |
| `swing_position__dist_to_high_12` | NOISE | 0% | 3% | 8% | 0.00452 | 0.00223 | 100% | 100% |
| `momentum__rsi_7` | NOISE | 0% | 8% | 3% | 0.00449 | 0.00224 | 100% | 100% |
| `sequence_patterns__hl_count_20` | NOISE | 3% | 11% | 6% | 0.00312 | 0.00130 | 100% | 100% |
| `sequence_patterns__lh_count_10` | NOISE | 3% | 3% | 3% | 0.01045 | 0.00216 | 100% | 100% |
| `macd_extended__divergence_10` | NOISE | 6% | 8% | 6% | 0.00135 | 0.00341 | 100% | 100% |
| `swing_position__dist_to_low_16` | NOISE | 0% | 3% | 3% | 0.00443 | 0.00693 | 100% | 100% |
| `sequence_patterns__ll_count_5` | NOISE | 6% | 3% | 8% | 0.00219 | 0.00323 | 100% | 100% |
| `returns__logret_lag_13` | NOISE | 3% | 8% | 0% | 0.00719 | 0.00000 | 100% | 0% |
| `returns__logret_lag_1` | NOISE | 3% | 8% | 0% | 0.00719 | 0.00000 | 100% | 0% |
| `sequence_patterns__hh_count_5` | NOISE | 0% | 6% | 3% | 0.00516 | 0.00188 | 100% | 100% |
| `macd_extended__hist_velocity` | NOISE | 3% | 6% | 3% | 0.00479 | 0.00220 | 100% | 100% |
| `sequence_patterns__lh_count_20` | NOISE | 3% | 3% | 6% | 0.00593 | 0.00106 | 100% | 100% |
| `sequence_patterns__trend_structure_10` | NOISE | 8% | 8% | 3% | 0.00414 | 0.00111 | 100% | 100% |
| `swing_position__dist_to_low_24` | NOISE | 0% | 0% | 11% | 0.00000 | 0.00498 | 0% | 100% |
| `ichimoku__price_vs_kijun` | NOISE | 0% | 0% | 8% | 0.00000 | 0.00654 | 0% | 100% |
| `sequence_patterns__is_wr7` | NOISE | 8% | 3% | 14% | 0.00028 | 0.00295 | 100% | 100% |
| `trend__ema_dist_200` | NOISE | 6% | 3% | 3% | 0.00387 | 0.00526 | 100% | 100% |
| `time__is_asia` | NOISE | 11% | 3% | 6% | 0.00424 | 0.00161 | 100% | 100% |
| `volatility__atr_ratio_100` | NOISE | 0% | 6% | 0% | 0.00827 | 0.00000 | 100% | 0% |
| `momentum__stoch_d_21` | NOISE | 0% | 0% | 8% | 0.00000 | 0.00461 | 0% | 100% |
| `time__month_cos` | NOISE | 8% | 6% | 8% | 0.00139 | 0.00126 | 100% | 67% |
| `trend__supertrend_dir` | NOISE | 3% | 3% | 6% | 0.00214 | 0.00220 | 100% | 100% |
| `multi_timeframe__4h_ema_cross` | NOISE | 6% | 6% | 8% | 0.00187 | 0.00063 | 100% | 100% |
| `ichimoku__price_vs_cloud` | NOISE | 6% | 6% | 6% | 0.00040 | 0.00265 | 100% | 100% |
| `time__is_weekend` | NOISE | 11% | 3% | 6% | 0.00081 | 0.00316 | 100% | 100% |
| `sequence_patterns__close_pos_in_8_range` | NOISE | 0% | 3% | 3% | 0.00124 | 0.00440 | 100% | 100% |
| `sequence_patterns__hh_count_20` | NOISE | 0% | 0% | 6% | 0.00000 | 0.00545 | 0% | 100% |
| `swing_position__swing_pos_16` | NOISE | 0% | 3% | 0% | 0.01033 | 0.00000 | 100% | 0% |
| `sequence_patterns__bullish_share_3` | NOISE | 0% | 0% | 6% | 0.00000 | 0.00512 | 0% | 100% |
| `returns__zscore_50` | NOISE | 0% | 11% | 0% | 0.00255 | 0.00000 | 100% | 0% |
| `regime__is_trending` | NOISE | 8% | 3% | 3% | 0.00112 | 0.00336 | 100% | 100% |
| `time__is_friday` | NOISE | 3% | 6% | 6% | 0.00064 | 0.00144 | 50% | 100% |
| `ichimoku__chikou_above_price` | NOISE | 3% | 3% | 8% | 0.00105 | 0.00094 | 100% | 67% |
| `sequence_patterns__hh_count_10` | NOISE | 0% | 6% | 0% | 0.00389 | 0.00000 | 100% | 0% |
| `swing_position__swing_pos_8` | NOISE | 0% | 0% | 3% | 0.00000 | 0.00777 | 0% | 100% |
| `time__month_sin` | NOISE | 0% | 6% | 8% | -0.00004 | 0.00149 | 50% | 100% |
| `microstructure__upper_wick_ratio` | NOISE | 0% | 0% | 3% | 0.00000 | 0.00710 | 0% | 100% |
| `microstructure__gap_open` | NOISE | 6% | 3% | 3% | 0.00074 | 0.00240 | 100% | 100% |
| `trend__ema_dist_20` | NOISE | 0% | 6% | 0% | 0.00302 | 0.00000 | 100% | 0% |
| `trend__macd_signal` | NOISE | 6% | 6% | 0% | 0.00251 | 0.00000 | 100% | 0% |
| `trend__ema_spread_20_50` | NOISE | 0% | 0% | 3% | 0.00000 | 0.00501 | 0% | 100% |
| `volatility__atr_ratio_50` | NOISE | 3% | 0% | 3% | 0.00000 | 0.00489 | 0% | 100% |
| `trend__ema_dist_100` | NOISE | 8% | 6% | 0% | 0.00183 | 0.00000 | 100% | 0% |
| `sequence_patterns__hl_count_10` | NOISE | 6% | 0% | 3% | 0.00000 | 0.00299 | 0% | 100% |
| `regime__is_strong_trend` | NOISE | 3% | 3% | 11% | 0.00007 | 0.00048 | 100% | 75% |
| `time__is_monday` | NOISE | 3% | 6% | 0% | 0.00103 | 0.00000 | 100% | 0% |
| `sequence_patterns__lh_count_5` | NOISE | 3% | 3% | 0% | 0.00154 | 0.00000 | 100% | 0% |
| `sequence_patterns__is_nr7` | NOISE | 3% | 6% | 3% | 0.00051 | -0.00000 | 50% | 0% |
| `sequence_patterns__is_inside_bar` | NOISE | 3% | 0% | 0% | 0.00000 | 0.00000 | 0% | 0% |
| `momentum__stoch_k_21` | NOISE | 8% | 0% | 0% | 0.00000 | 0.00000 | 0% | 0% |
| `sequence_patterns__bullish_share_8` | NOISE | 3% | 0% | 0% | 0.00000 | 0.00000 | 0% | 0% |
| `sequence_patterns__is_outside_bar` | NOISE | 6% | 0% | 0% | 0.00000 | 0.00000 | 0% | 0% |
| `microstructure__lower_wick_ratio` | NOISE | 3% | 0% | 0% | 0.00000 | 0.00000 | 0% | 0% |
| `sequence_patterns__bullish_share_5` | NOISE | 3% | 0% | 0% | 0.00000 | 0.00000 | 0% | 0% |
| `momentum__stoch_k_14` | NOISE | 3% | 0% | 0% | 0.00000 | 0.00000 | 0% | 0% |
| `time__dom_sin` | SHORT_ONLY | 44% | 11% | 36% | 0.00707 | 0.01086 | 100% | 100% |
| `swing_position__dist_to_high_8` | SHORT_ONLY | 0% | 6% | 25% | 0.00457 | 0.01037 | 100% | 100% |
| `trend__ema_dist_10` | SHORT_ONLY | 0% | 6% | 25% | 0.00238 | 0.00555 | 50% | 100% |
| `volatility__atr_ratio_200` | STABLE_BOTH | 28% | 28% | 25% | 0.01125 | 0.00652 | 100% | 100% |
| `volume__obv` | STABLE_BOTH | 67% | 39% | 25% | 0.00995 | 0.00415 | 100% | 100% |
| `multi_timeframe__1d_trend` | STABLE_BOTH | 58% | 25% | 42% | 0.00523 | 0.00569 | 100% | 100% |
| `multi_timeframe__1d_atr_pct` | STABLE_BOTH | 33% | 31% | 22% | 0.00370 | 0.00523 | 100% | 100% |
| `regime__ret_kurt_50` | STAGE1_TRAP | 44% | 14% | 11% | 0.02058 | 0.01412 | 100% | 100% |
| `multi_timeframe__4h_atr_pct` | STAGE1_TRAP | 50% | 22% | 22% | 0.00855 | 0.00811 | 100% | 88% |
| `regime__ret_skew_50` | STAGE1_TRAP | 53% | 14% | 22% | 0.01043 | 0.00873 | 100% | 100% |
| `multi_timeframe__4h_adx` | STAGE1_TRAP | 44% | 8% | 22% | 0.01368 | 0.00878 | 100% | 100% |
| `multi_timeframe__1d_ema_dist_20` | STAGE1_TRAP | 61% | 19% | 17% | 0.00665 | 0.00647 | 100% | 100% |
| `multi_timeframe__4h_rsi_14` | STAGE1_TRAP | 42% | 8% | 17% | 0.00657 | 0.00472 | 100% | 100% |
| `multi_timeframe__4h_ema_dist_20` | STAGE1_TRAP | 50% | 3% | 0% | 0.00417 | 0.00000 | 100% | 0% |
| `volume__cmf_20` | WEAK_STABLE | 3% | 17% | 25% | 0.01321 | 0.01282 | 100% | 100% |
| `momentum__cci_21` | WEAK_STABLE | 22% | 28% | 17% | 0.00804 | 0.01610 | 100% | 100% |
| `macd_extended__bars_since_hist_flip` | WEAK_STABLE | 0% | 25% | 19% | 0.01247 | 0.00879 | 100% | 100% |
| `volatility__bb_width_50` | WEAK_STABLE | 33% | 19% | 22% | 0.00928 | 0.00905 | 100% | 100% |
| `volatility__realized_vol_10` | WEAK_STABLE | 33% | 17% | 17% | 0.00919 | 0.01314 | 100% | 100% |
| `time__hours_to_friday_8utc` | WEAK_STABLE | 25% | 19% | 22% | 0.00534 | 0.00887 | 86% | 100% |
| `momentum__cci_14` | WEAK_STABLE | 6% | 17% | 19% | 0.00753 | 0.00873 | 100% | 100% |
| `returns__autocorr_1_20` | WEAK_STABLE | 3% | 25% | 19% | 0.00713 | 0.00590 | 100% | 100% |
| `volume__obv_change_10` | WEAK_STABLE | 6% | 22% | 17% | 0.00649 | 0.00769 | 100% | 100% |
| `volatility__realized_vol_60` | WEAK_STABLE | 33% | 17% | 25% | 0.00626 | 0.00640 | 100% | 100% |
| `microstructure__body_ratio` | WEAK_STABLE | 3% | 17% | 17% | 0.00547 | 0.00993 | 100% | 100% |
| `multi_timeframe__4h_price_vs_ema200` | WEAK_STABLE | 36% | 17% | 17% | 0.00599 | 0.00420 | 100% | 83% |

## Рекомендованные feature sets

### Для PPR_LONG модели (5 фич)
```yaml
features:
  - volatility__atr_ratio_200
  - volume__obv
  - multi_timeframe__1d_trend
  - multi_timeframe__1d_atr_pct
  - returns__autocorr_1_50
```

### Для PPR_SHORT модели (7 фич)
```yaml
features:
  - volatility__atr_ratio_200
  - volume__obv
  - multi_timeframe__1d_trend
  - multi_timeframe__1d_atr_pct
  - time__dom_sin
  - swing_position__dist_to_high_8
  - trend__ema_dist_10
```

### 🔴 ИСКЛЮЧИТЬ — STAGE1_TRAP (7 фич)
Эти фичи топовые на all-bars прогоне, но не работают на PPR-барах в обоих направлениях.
**Если бы делали отбор без mask — попали бы именно они.**

- `regime__ret_kurt_50`
- `multi_timeframe__4h_atr_pct`
- `regime__ret_skew_50`
- `multi_timeframe__4h_adx`
- `multi_timeframe__1d_ema_dist_20`
- `multi_timeframe__4h_rsi_14`
- `multi_timeframe__4h_ema_dist_20`