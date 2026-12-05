# Feature Lab: mp_20260523_122830_OP_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `OP/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **221**
- After correlation prune: **173**
- After MI top-N: **60**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `multi_timeframe__1d_trend` | 0.02700 | 0.0352 |
| 2 | `sequence_patterns__lh_count_10` | 0.01045 | 0.0468 |
| 3 | `momentum__cci_14` | 0.01023 | 0.0277 |
| 4 | `volatility__bb_width_50` | 0.00990 | 0.0487 |
| 5 | `microstructure__gap_filled` | 0.00946 | 0.0393 |
| 6 | `volume__vol_ratio_100` | 0.00811 | 0.0234 |
| 7 | `returns__cum_ret_3` | 0.00774 | 0.0294 |
| 8 | `swing_position__dist_to_low_12` | 0.00674 | 0.0600 |
| 9 | `momentum__cci_21` | 0.00646 | 0.0439 |
| 10 | `returns__zscore_50` | 0.00543 | 0.0333 |
| 11 | `momentum__willr_14` | 0.00529 | 0.0552 |
| 12 | `returns__logret_lag_8` | 0.00455 | 0.0470 |
| 13 | `momentum__roc_20` | 0.00439 | 0.0211 |
| 14 | `sequence_patterns__is_wr4` | 0.00264 | 0.0293 |
| 15 | `ichimoku__price_to_cloud_top` | 0.00238 | 0.0806 |
| 16 | `volatility__realized_vol_10` | 0.00237 | 0.0806 |
| 17 | `regime__hurst_50` | 0.00154 | 0.0270 |
| 18 | `momentum__rsi_50` | 0.00145 | 0.0671 |
| 19 | `macd_extended__divergence_10` | 0.00137 | 0.0722 |
| 20 | `sequence_patterns__ll_count_10` | 0.00100 | 0.0206 |
| 21 | `trend__dmn_28` | 0.00080 | 0.0554 |
| 22 | `time__is_monday` | 0.00080 | 0.0664 |
| 23 | `sequence_patterns__is_wr7` | 0.00038 | 0.0377 |
| 24 | `ichimoku__chikou_above_price` | 0.00015 | 0.0260 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns__zscore_50` | 9.45 ⚠️ |
| `momentum__rsi_50` | 8.44 ⚠️ |
| `momentum__willr_14` | 8.12 ⚠️ |
| `swing_position__dist_to_low_12` | 7.76 ⚠️ |
| `ichimoku__price_to_cloud_top` | 6.99 ⚠️ |
| `trend__dmn_28` | 6.07 ⚠️ |
| `momentum__roc_20` | 4.07 ✅ |
| `momentum__cci_14` | 3.75 ✅ |
| `ichimoku__chikou_above_price` | 3.03 ✅ |
| `momentum__cci_21` | 2.99 ✅ |
| `sequence_patterns__lh_count_10` | 2.57 ✅ |
| `sequence_patterns__ll_count_10` | 2.23 ✅ |
| `sequence_patterns__is_wr4` | 2.19 ✅ |
| `sequence_patterns__is_wr7` | 2.19 ✅ |
| `volatility__realized_vol_10` | 2.04 ✅ |
| `volatility__bb_width_50` | 1.93 ✅ |
| `returns__cum_ret_3` | 1.63 ✅ |
| `volume__vol_ratio_100` | 1.28 ✅ |
| `regime__hurst_50` | 1.27 ✅ |
| `multi_timeframe__1d_trend` | 1.23 ✅ |
| `returns__logret_lag_8` | 1.22 ✅ |
| `macd_extended__divergence_10` | 1.19 ✅ |
| `time__is_monday` | 1.14 ✅ |
| `microstructure__gap_filled` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.02700, top_mi=0.0806, max_vif=9.45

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

![joint_momentum_cci_14](plots/joint_momentum_cci_14.png)

![joint_multi_timeframe_1d_trend](plots/joint_multi_timeframe_1d_trend.png)

![joint_sequence_patterns_lh_count_10](plots/joint_sequence_patterns_lh_count_10.png)
