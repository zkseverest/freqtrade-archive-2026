# Feature Lab: mp_20260523_122830_FIL_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `FIL/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **220**
- After correlation prune: **177**
- After MI top-N: **60**
- After permutation importance: **18**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ichimoku__cloud_thickness` | 0.01906 | 0.0375 |
| 2 | `volatility__bb_width_50` | 0.01600 | 0.0772 |
| 3 | `momentum__cci_28` | 0.00990 | 0.0299 |
| 4 | `sequence_patterns__outside_bar_density_10` | 0.00807 | 0.0628 |
| 5 | `sequence_patterns__range_expansion_10_50` | 0.00760 | 0.1193 |
| 6 | `macd_extended__hist_velocity` | 0.00731 | 0.0455 |
| 7 | `sequence_patterns__close_pos_in_3_range` | 0.00476 | 0.0465 |
| 8 | `ichimoku__tk_spread` | 0.00435 | 0.0769 |
| 9 | `sequence_patterns__hh_count_5` | 0.00430 | 0.0431 |
| 10 | `momentum__cci_21` | 0.00389 | 0.0528 |
| 11 | `multi_timeframe__4h_trend` | 0.00382 | 0.0613 |
| 12 | `sequence_patterns__trend_structure_10` | 0.00374 | 0.0299 |
| 13 | `regime__ret_skew_50` | 0.00275 | 0.0553 |
| 14 | `sequence_patterns__close_pos_in_8_range` | 0.00124 | 0.0452 |
| 15 | `sequence_patterns__same_dir_count_8` | 0.00034 | 0.0274 |
| 16 | `multi_timeframe__1d_trend` | 0.00033 | 0.0519 |
| 17 | `time__month_sin` | 0.00022 | 0.0630 |
| 18 | `sequence_patterns__same_dir_count_3` | 0.00005 | 0.0638 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `momentum__cci_28` | 5.31 ⚠️ |
| `momentum__cci_21` | 5.28 ⚠️ |
| `sequence_patterns__close_pos_in_8_range` | 2.70 ✅ |
| `sequence_patterns__trend_structure_10` | 2.41 ✅ |
| `macd_extended__hist_velocity` | 2.41 ✅ |
| `volatility__bb_width_50` | 2.31 ✅ |
| `multi_timeframe__4h_trend` | 2.26 ✅ |
| `sequence_patterns__same_dir_count_8` | 2.05 ✅ |
| `sequence_patterns__hh_count_5` | 1.92 ✅ |
| `sequence_patterns__close_pos_in_3_range` | 1.77 ✅ |
| `regime__ret_skew_50` | 1.68 ✅ |
| `sequence_patterns__range_expansion_10_50` | 1.67 ✅ |
| `ichimoku__tk_spread` | 1.63 ✅ |
| `multi_timeframe__1d_trend` | 1.34 ✅ |
| `sequence_patterns__same_dir_count_3` | 1.29 ✅ |
| `time__month_sin` | 1.22 ✅ |
| `ichimoku__cloud_thickness` | 1.16 ✅ |
| `sequence_patterns__outside_bar_density_10` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=18, top_perm=0.01906, top_mi=0.1193, max_vif=5.31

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

![joint_ichimoku_cloud_thickness](plots/joint_ichimoku_cloud_thickness.png)

![joint_momentum_cci_28](plots/joint_momentum_cci_28.png)

![joint_volatility_bb_width_50](plots/joint_volatility_bb_width_50.png)
