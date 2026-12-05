# Feature Lab: pp_band_ch_pct24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'pct', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_20` | 0.02409 | 0.2326 |
| 2 | `ma_geometry__slope_short_10` | 0.01774 | 0.0112 |
| 3 | `ma_cross_context__dist_low_w2` | 0.00917 | 0.0420 |
| 4 | `ma_geometry__bar_above_long` | 0.00897 | 0.0345 |
| 5 | `ma_cross_context__bb_width_rank_200` | 0.00694 | 0.0602 |
| 6 | `ma_geometry__bar_range` | 0.00672 | 0.0059 |
| 7 | `ma_geometry__slope_long_r2_20` | 0.00618 | 0.0110 |
| 8 | `ma_cross_context__di_minus` | 0.00517 | 0.0427 |
| 9 | `ma_geometry__dist_z_50` | 0.00493 | 0.0292 |
| 10 | `ma_cross_context__adx_change_1` | 0.00467 | 0.0045 |
| 11 | `ma_cross_context__adx_fast_slow` | 0.00467 | 0.0101 |
| 12 | `ma_cross_context__vol_x_adx` | 0.00402 | 0.0450 |
| 13 | `ma_cross_context__range_m1_over_w1` | 0.00354 | 0.0659 |
| 14 | `ma_cross_context__cusum_flips_96` | 0.00303 | 0.0349 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_rank_200` | 2.72 ✅ |
| `ma_cross_context__bb_width_20` | 2.23 ✅ |
| `ma_geometry__dist_z_50` | 1.99 ✅ |
| `ma_geometry__bar_above_long` | 1.92 ✅ |
| `ma_cross_context__vol_x_adx` | 1.81 ✅ |
| `ma_cross_context__dist_low_w2` | 1.75 ✅ |
| `ma_cross_context__di_minus` | 1.69 ✅ |
| `ma_cross_context__adx_change_1` | 1.34 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.29 ✅ |
| `ma_geometry__slope_short_10` | 1.26 ✅ |
| `ma_geometry__bar_range` | 1.25 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.18 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.17 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02409, top_mi=0.2326, max_vif=2.72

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_geometry_slope_short_10](plots/joint_ma_geometry_slope_short_10.png)
