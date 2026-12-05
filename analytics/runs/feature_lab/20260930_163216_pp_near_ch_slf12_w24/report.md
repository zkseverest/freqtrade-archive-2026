# Feature Lab: pp_near_ch_slf12_w24

**Target:** `ma_cross_stop_survival` {'horizon': 12, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **89**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_low_w2` | 0.03600 | 0.0446 |
| 2 | `ma_geometry__dist_z_50` | 0.00976 | 0.0316 |
| 3 | `ma_geometry_ext__ribbon_width` | 0.00976 | 0.0000 |
| 4 | `ma_cross_context__range_w1` | 0.00954 | 0.0162 |
| 5 | `ma_cross_context__range_m1_over_w1` | 0.00920 | 0.0110 |
| 6 | `ma_cross_context__adx_slope_5` | 0.00895 | 0.0252 |
| 7 | `ma_cross_context__gap_low_w1_m1` | 0.00840 | 0.0181 |
| 8 | `ma_cross_context__cusum_align_f_s` | 0.00563 | 0.0079 |
| 9 | `ma_geometry_ext__slope_short_std_20` | 0.00364 | 0.0094 |
| 10 | `ma_geometry__slope_short_streak` | 0.00344 | 0.0320 |
| 11 | `ma_geometry__dist_pct_rank_200` | 0.00315 | 0.0000 |
| 12 | `ma_geometry_ext__short_vs_mid` | 0.00296 | 0.0284 |
| 13 | `ma_cross_context__vol_x_adx` | 0.00173 | 0.0396 |
| 14 | `ma_geometry_ext__atr_vs_dist` | 0.00151 | 0.0047 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__short_vs_mid` | 5.13 ⚠️ |
| `ma_geometry__dist_z_50` | 4.34 ✅ |
| `ma_geometry__slope_short_streak` | 2.54 ✅ |
| `ma_geometry__dist_pct_rank_200` | 2.42 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 2.12 ✅ |
| `ma_cross_context__range_w1` | 2.01 ✅ |
| `ma_cross_context__dist_low_w2` | 1.98 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.82 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.72 ✅ |
| `ma_cross_context__vol_x_adx` | 1.52 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.49 ✅ |
| `ma_cross_context__adx_slope_5` | 1.36 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.25 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03600, top_mi=0.0446, max_vif=5.13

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

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_geometry_dist_z_50](plots/joint_ma_geometry_dist_z_50.png)

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)
