# Feature Lab: pp_bch_ch_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.5, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.01538 | 0.6226 |
| 2 | `ma_cross_context__rvol_ratio_10_50` | 0.01271 | 0.0376 |
| 3 | `ma_geometry__dist_pct_rank_200` | 0.00988 | 0.0208 |
| 4 | `ma_geometry__slope_long_r2_20` | 0.00902 | 0.0644 |
| 5 | `ma_cross_context__bb_width_rank_200` | 0.00664 | 0.1027 |
| 6 | `ma_geometry__dist_pct` | 0.00551 | 0.0504 |
| 7 | `ma_cross_context__range_m1_over_w1` | 0.00442 | 0.1087 |
| 8 | `ma_cross_context__dist_high_m1` | 0.00391 | 0.0540 |
| 9 | `ma_geometry__dist_min_20` | 0.00330 | 0.0236 |
| 10 | `ma_geometry_ext__dist_reg_r2_10` | 0.00257 | 0.0131 |
| 11 | `ma_geometry_ext__mid_vs_long` | 0.00221 | 0.0109 |
| 12 | `ma_cross_context__cusum_net_s` | 0.00202 | 0.0208 |
| 13 | `ma_cross_context__gap_low_w1_m1` | 0.00198 | 0.0334 |
| 14 | `ma_cross_context__vol_rank_200` | 0.00184 | 0.2375 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__range_m1_over_w1` | 3.72 ✅ |
| `ma_cross_context__dist_high_m1` | 3.55 ✅ |
| `ma_cross_context__vol_rank_200` | 2.87 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 2.62 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.53 ✅ |
| `ma_cross_context__parkinson_20` | 1.72 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.69 ✅ |
| `ma_geometry__dist_min_20` | 1.53 ✅ |
| `ma_cross_context__cusum_net_s` | 1.49 ✅ |
| `ma_geometry__dist_pct` | 1.46 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.41 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.32 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.18 ✅ |
| `ma_geometry_ext__mid_vs_long` | 1.16 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01538, top_mi=0.6226, max_vif=3.72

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

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)

![joint_ma_geometry_dist_pct_rank_200](plots/joint_ma_geometry_dist_pct_rank_200.png)
