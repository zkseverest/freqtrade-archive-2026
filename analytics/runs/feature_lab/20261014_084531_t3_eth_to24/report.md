# Feature Lab: t3_eth_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 12, 'long': 48, 'kind': 'wma'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.02976 | 0.0653 |
| 2 | `ma_cross_context__cusum_align_f_s` | 0.01461 | 0.0081 |
| 3 | `ma_cross_context__parkinson_20` | 0.01363 | 0.0170 |
| 4 | `ma_cross_context__rvol_ratio_10_50` | 0.01078 | 0.0064 |
| 5 | `ma_geometry__approach_gap` | 0.00717 | 0.0000 |
| 6 | `ma_geometry__slope_long_r2_20` | 0.00645 | 0.0330 |
| 7 | `ma_geometry__dist_min_20` | 0.00551 | 0.0192 |
| 8 | `ma_cross_context__gap_low_w1_m1` | 0.00546 | 0.0057 |
| 9 | `ma_cross_context__cusum_net_s` | 0.00466 | 0.0144 |
| 10 | `ma_cross_context__dist_low_w1` | 0.00430 | 0.0080 |
| 11 | `ma_geometry__slope_short_r2_10` | 0.00390 | 0.0000 |
| 12 | `ma_geometry__lower_wick` | 0.00351 | 0.0000 |
| 13 | `ma_cross_context__adx_fast_slow` | 0.00229 | 0.0176 |
| 14 | `ma_geometry_ext__ribbon_width` | 0.00210 | 0.0100 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_rank_200` | 2.05 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.95 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.75 ✅ |
| `ma_cross_context__dist_low_w1` | 1.67 ✅ |
| `ma_cross_context__parkinson_20` | 1.63 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.56 ✅ |
| `ma_geometry__dist_min_20` | 1.45 ✅ |
| `ma_cross_context__cusum_net_s` | 1.33 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.28 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.22 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.20 ✅ |
| `ma_geometry__approach_gap` | 1.18 ✅ |
| `ma_geometry__lower_wick` | 1.11 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02976, top_mi=0.0653, max_vif=2.05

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

![joint_ma_cross_context_cusum_align_f_s](plots/joint_ma_cross_context_cusum_align_f_s.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
