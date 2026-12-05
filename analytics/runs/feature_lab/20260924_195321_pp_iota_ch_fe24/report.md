# Feature Lab: pp_iota_ch_fe24

**Target:** `ma_cross_path` {'horizon': 24, 'mode': 'fwd_eff', 'short': 20, 'long': 100, 'kind': 'wma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__cusum_net_s` | 0.02119 | 0.0336 |
| 2 | `ma_cross_context__di_minus` | 0.01930 | 0.0424 |
| 3 | `ma_cross_context__parkinson_20` | 0.01035 | 0.0076 |
| 4 | `ma_geometry__upper_wick` | 0.00675 | 0.0354 |
| 5 | `ma_geometry_ext__dist_reg_r2_10` | 0.00571 | 0.0549 |
| 6 | `ma_cross_context__adx_rank_200` | 0.00522 | 0.0353 |
| 7 | `ma_cross_context__dist_low_w2` | 0.00488 | 0.0137 |
| 8 | `ma_geometry__slope_long_20` | 0.00439 | 0.0387 |
| 9 | `ma_cross_context__adx_change_1` | 0.00418 | 0.0844 |
| 10 | `ma_cross_context__vol_rank_200` | 0.00281 | 0.0397 |
| 11 | `ma_cross_context__di_plus` | 0.00266 | 0.0598 |
| 12 | `ma_cross_context__bb_width_20` | 0.00258 | 0.0016 |
| 13 | `ma_cross_context__dist_high_w2` | 0.00257 | 0.0218 |
| 14 | `ma_geometry__slope_agree` | 0.00189 | 0.0301 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 4.23 ✅ |
| `ma_cross_context__parkinson_20` | 3.61 ✅ |
| `ma_cross_context__di_minus` | 3.58 ✅ |
| `ma_cross_context__di_plus` | 3.49 ✅ |
| `ma_cross_context__vol_rank_200` | 1.95 ✅ |
| `ma_cross_context__dist_low_w2` | 1.84 ✅ |
| `ma_cross_context__cusum_net_s` | 1.59 ✅ |
| `ma_cross_context__dist_high_w2` | 1.55 ✅ |
| `ma_cross_context__adx_rank_200` | 1.51 ✅ |
| `ma_geometry__slope_long_20` | 1.46 ✅ |
| `ma_geometry__slope_agree` | 1.37 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.34 ✅ |
| `ma_cross_context__adx_change_1` | 1.27 ✅ |
| `ma_geometry__upper_wick` | 1.22 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02119, top_mi=0.0844, max_vif=4.23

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

![joint_ma_cross_context_cusum_net_s](plots/joint_ma_cross_context_cusum_net_s.png)

![joint_ma_cross_context_di_minus](plots/joint_ma_cross_context_di_minus.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)
