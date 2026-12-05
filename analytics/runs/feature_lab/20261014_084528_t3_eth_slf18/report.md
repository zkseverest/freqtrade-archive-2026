# Feature Lab: t3_eth_slf18

**Target:** `ma_cross_stop_survival` {'horizon': 18, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 12, 'long': 48, 'kind': 'wma'}
**Pair:** `ETH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__gap_low_w1_m1` | 0.01438 | 0.0119 |
| 2 | `ma_cross_context__bars_since_high_w1` | 0.01251 | 0.0378 |
| 3 | `ma_geometry__dist_std_20` | 0.00892 | 0.0000 |
| 4 | `ma_geometry_ext__curv_short_5` | 0.00883 | 0.0001 |
| 5 | `ma_cross_context__adx_change_1` | 0.00755 | 0.0050 |
| 6 | `ma_geometry_ext__px_vs_xlong` | 0.00710 | 0.0151 |
| 7 | `ma_cross_context__cusum_bars_since_f` | 0.00682 | 0.0038 |
| 8 | `ma_cross_context__di_minus` | 0.00602 | 0.0142 |
| 9 | `ma_cross_context__vol_rank_200` | 0.00518 | 0.0297 |
| 10 | `ma_cross_context__vol_x_adx` | 0.00384 | 0.0172 |
| 11 | `ma_cross_context__range_m1_over_w1` | 0.00304 | 0.0338 |
| 12 | `ma_cross_context__cusum_align_f_s` | 0.00283 | 0.0025 |
| 13 | `ma_geometry_ext__ribbon_width` | 0.00281 | 0.0000 |
| 14 | `ma_cross_context__bars_since_low_w1` | 0.00270 | 0.0087 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 2.63 ✅ |
| `ma_cross_context__di_minus` | 2.63 ✅ |
| `ma_cross_context__vol_x_adx` | 2.49 ✅ |
| `ma_cross_context__vol_rank_200` | 2.15 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.07 ✅ |
| `ma_geometry_ext__curv_short_5` | 1.99 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.91 ✅ |
| `ma_geometry__dist_std_20` | 1.90 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.81 ✅ |
| `ma_cross_context__adx_change_1` | 1.51 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.38 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.32 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.30 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01438, top_mi=0.0378, max_vif=2.63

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

![joint_ma_cross_context_bars_since_high_w1](plots/joint_ma_cross_context_bars_since_high_w1.png)

![joint_ma_cross_context_gap_low_w1_m1](plots/joint_ma_cross_context_gap_low_w1_m1.png)

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)
