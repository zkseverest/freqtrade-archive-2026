# Feature Lab: mp_20260523_122830_XMR_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `XMR/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **221**
- After correlation prune: **174**
- After MI top-N: **60**
- After permutation importance: **23**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `microstructure__close_position` | 0.02813 | 0.0643 |
| 2 | `ichimoku__chikou_dist` | 0.01440 | 0.0207 |
| 3 | `volume__vol_zscore_50` | 0.01336 | 0.0197 |
| 4 | `time__dow_sin` | 0.00862 | 0.0477 |
| 5 | `trend__dmn_28` | 0.00781 | 0.0610 |
| 6 | `sequence_patterns__range_expansion_5_20` | 0.00754 | 0.0238 |
| 7 | `returns__ret_lag_1` | 0.00712 | 0.0221 |
| 8 | `ichimoku__senkou_a_vs_b` | 0.00482 | 0.0541 |
| 9 | `volatility__bb_width_20` | 0.00458 | 0.0176 |
| 10 | `multi_timeframe__1d_trend` | 0.00308 | 0.0265 |
| 11 | `multi_timeframe__1d_ema_dist_20` | 0.00275 | 0.0225 |
| 12 | `swing_position__dist_to_high_240` | 0.00201 | 0.0372 |
| 13 | `ichimoku__cloud_thickness` | 0.00183 | 0.0174 |
| 14 | `time__is_europe` | 0.00149 | 0.0539 |
| 15 | `volatility__realized_vol_60` | 0.00122 | 0.0907 |
| 16 | `sequence_patterns__ll_count_5` | 0.00105 | 0.0595 |
| 17 | `regime__is_strong_trend` | 0.00082 | 0.0188 |
| 18 | `volatility__atr_ratio_200` | 0.00060 | 0.0356 |
| 19 | `microstructure__gap_filled` | 0.00050 | 0.0457 |
| 20 | `sequence_patterns__is_wr7` | 0.00048 | 0.0369 |
| 21 | `time__month_cos` | 0.00039 | 0.0640 |
| 22 | `swing_position__dist_to_low_120` | 0.00038 | 0.0979 |
| 23 | `time__is_monday` | 0.00006 | 0.0242 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__1d_ema_dist_20` | 4.78 ✅ |
| `volatility__atr_ratio_200` | 4.70 ✅ |
| `volatility__bb_width_20` | 4.10 ✅ |
| `multi_timeframe__1d_trend` | 3.50 ✅ |
| `trend__dmn_28` | 3.09 ✅ |
| `volatility__realized_vol_60` | 2.86 ✅ |
| `ichimoku__chikou_dist` | 2.70 ✅ |
| `swing_position__dist_to_low_120` | 2.59 ✅ |
| `swing_position__dist_to_high_240` | 2.41 ✅ |
| `ichimoku__senkou_a_vs_b` | 2.36 ✅ |
| `volume__vol_zscore_50` | 1.86 ✅ |
| `sequence_patterns__range_expansion_5_20` | 1.71 ✅ |
| `regime__is_strong_trend` | 1.47 ✅ |
| `returns__ret_lag_1` | 1.42 ✅ |
| `ichimoku__cloud_thickness` | 1.33 ✅ |
| `time__is_europe` | 1.29 ✅ |
| `sequence_patterns__ll_count_5` | 1.26 ✅ |
| `time__month_cos` | 1.25 ✅ |
| `sequence_patterns__is_wr7` | 1.23 ✅ |
| `time__dow_sin` | 1.22 ✅ |
| `time__is_monday` | 1.13 ✅ |
| `microstructure__close_position` | 1.09 ✅ |
| `microstructure__gap_filled` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=23, top_perm=0.02813, top_mi=0.0979, max_vif=4.78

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

![joint_ichimoku_chikou_dist](plots/joint_ichimoku_chikou_dist.png)

![joint_microstructure_close_position](plots/joint_microstructure_close_position.png)

![joint_volume_vol_zscore_50](plots/joint_volume_vol_zscore_50.png)
