# Feature Lab: t2_ltc_r24_w24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `LTC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.02616 | 0.2200 |
| 2 | `ma_cross_context__vol_x_adx` | 0.00794 | 0.0257 |
| 3 | `ma_geometry__body_to_range` | 0.00764 | 0.0091 |
| 4 | `ma_cross_context__cusum_bars_since_s` | 0.00615 | 0.0560 |
| 5 | `ma_geometry__slope_long_3` | 0.00484 | 0.0157 |
| 6 | `ma_geometry__bar_range` | 0.00287 | 0.0000 |
| 7 | `ma_geometry__lower_wick` | 0.00286 | 0.0000 |
| 8 | `ma_geometry_ext__slope_rank_short_100` | 0.00201 | 0.0111 |
| 9 | `ma_cross_context__cusum_fill_pos_s` | 0.00171 | 0.0031 |
| 10 | `ma_cross_context__dist_low_w2` | 0.00125 | 0.0196 |
| 11 | `ma_geometry__slope_agree` | 0.00089 | 0.0000 |
| 12 | `ma_cross_context__di_ratio` | 0.00089 | 0.0255 |
| 13 | `ma_cross_context__bb_width_20` | 0.00072 | 0.1176 |
| 14 | `ma_cross_context__dist_low_m1` | 0.00021 | 0.0704 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 5.82 ⚠️ |
| `ma_cross_context__parkinson_20` | 5.40 ⚠️ |
| `ma_cross_context__di_ratio` | 3.64 ✅ |
| `ma_geometry_ext__slope_rank_short_100` | 2.68 ✅ |
| `ma_geometry__lower_wick` | 2.53 ✅ |
| `ma_geometry__bar_range` | 2.42 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 2.29 ✅ |
| `ma_cross_context__dist_low_m1` | 2.13 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.97 ✅ |
| `ma_cross_context__dist_low_w2` | 1.96 ✅ |
| `ma_geometry__slope_long_3` | 1.68 ✅ |
| `ma_geometry__body_to_range` | 1.67 ✅ |
| `ma_cross_context__vol_x_adx` | 1.29 ✅ |
| `ma_geometry__slope_agree` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02616, top_mi=0.2200, max_vif=5.82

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)
