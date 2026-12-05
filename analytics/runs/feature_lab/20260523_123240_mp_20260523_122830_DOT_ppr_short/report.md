# Feature Lab: mp_20260523_122830_DOT_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `DOT/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **220**
- After correlation prune: **179**
- After MI top-N: **60**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time__dow_sin` | 0.02449 | 0.0280 |
| 2 | `multi_timeframe__4h_atr_pct` | 0.01883 | 0.0449 |
| 3 | `swing_position__swing_pos_240` | 0.01330 | 0.0828 |
| 4 | `returns__ret_lag_8` | 0.01255 | 0.0242 |
| 5 | `returns__logret_lag_5` | 0.01137 | 0.0580 |
| 6 | `time__dom_cos` | 0.01008 | 0.0316 |
| 7 | `macd_extended__hist_energy_20` | 0.00910 | 0.0470 |
| 8 | `sequence_patterns__ll_count_5` | 0.00805 | 0.0779 |
| 9 | `sequence_patterns__close_pos_in_5_range` | 0.00667 | 0.0299 |
| 10 | `volatility__realized_vol_30` | 0.00591 | 0.0328 |
| 11 | `volume__cmf_50` | 0.00543 | 0.0242 |
| 12 | `volume__vol_ratio_20` | 0.00526 | 0.0430 |
| 13 | `sequence_patterns__range_expansion_10_50` | 0.00465 | 0.0364 |
| 14 | `microstructure__cvd_change_20` | 0.00442 | 0.0421 |
| 15 | `returns__autocorr_1_20` | 0.00437 | 0.0221 |
| 16 | `trend__adx_28` | 0.00362 | 0.0992 |
| 17 | `regime__ret_skew_50` | 0.00281 | 0.0550 |
| 18 | `volume__eom_14` | 0.00240 | 0.0392 |
| 19 | `sequence_patterns__outside_bar_density_10` | 0.00238 | 0.0352 |
| 20 | `momentum__rsi_28` | 0.00093 | 0.0370 |
| 21 | `time__month_sin` | 0.00017 | 0.0250 |
| 22 | `multi_timeframe__4h_price_vs_ema200` | 0.00017 | 0.0301 |
| 23 | `time__is_us` | 0.00007 | 0.0301 |
| 24 | `time__month_cos` | 0.00005 | 0.0217 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `momentum__rsi_28` | 6.62 ⚠️ |
| `multi_timeframe__4h_atr_pct` | 4.85 ✅ |
| `volatility__realized_vol_30` | 4.61 ✅ |
| `multi_timeframe__4h_price_vs_ema200` | 3.31 ✅ |
| `macd_extended__hist_energy_20` | 3.26 ✅ |
| `swing_position__swing_pos_240` | 3.14 ✅ |
| `volume__cmf_50` | 2.30 ✅ |
| `microstructure__cvd_change_20` | 2.28 ✅ |
| `time__month_cos` | 2.08 ✅ |
| `volume__eom_14` | 1.76 ✅ |
| `time__month_sin` | 1.70 ✅ |
| `regime__ret_skew_50` | 1.48 ✅ |
| `sequence_patterns__range_expansion_10_50` | 1.44 ✅ |
| `volume__vol_ratio_20` | 1.42 ✅ |
| `trend__adx_28` | 1.40 ✅ |
| `sequence_patterns__close_pos_in_5_range` | 1.38 ✅ |
| `time__dom_cos` | 1.36 ✅ |
| `sequence_patterns__ll_count_5` | 1.30 ✅ |
| `returns__ret_lag_8` | 1.28 ✅ |
| `time__is_us` | 1.28 ✅ |
| `returns__autocorr_1_20` | 1.22 ✅ |
| `sequence_patterns__outside_bar_density_10` | 1.21 ✅ |
| `time__dow_sin` | 1.19 ✅ |
| `returns__logret_lag_5` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.02449, top_mi=0.0992, max_vif=6.62

**Next steps:**
- Передать selected_features.yaml в Model Lab
- Зафиксировать список фич и таргет в FreqAI стратегии
- Запустить walk-forward валидацию

## Visualizations

### Funnel
![Funnel](plots/01_funnel.png)

### Group survival
![Group survival](plots/02_group_survival.png)

### Correlation before pruning
![Correlation before pruning](plots/03_corr_before.png)

### Correlation after pruning
![Correlation after pruning](plots/04_corr_after.png)

### Cluster map (multicollinearity)
![Cluster map (multicollinearity)](plots/05_clustermap.png)

### PCA projection
![PCA projection](plots/06_pca.png)

### Mutual Information top-30
![Mutual Information top-30](plots/07_mi_top.png)

### Permutation importance top-30
![Permutation importance top-30](plots/08_perm_top.png)

### MI vs Permutation
![MI vs Permutation](plots/09_mi_vs_perm.png)

### VIF
![VIF](plots/10_vif.png)

### Features time series
![Features time series](plots/11_features_timeseries.png)

### Feature vs Target (hexbin)

![joint_multi_timeframe_4h_atr_pct](plots/joint_multi_timeframe_4h_atr_pct.png)

![joint_swing_position_swing_pos_240](plots/joint_swing_position_swing_pos_240.png)

![joint_time_dow_sin](plots/joint_time_dow_sin.png)
