# Feature Lab: fn_DASH_sl14

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'margin', 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `DASH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__pos_in_m1` | 0.03597 | 0.0209 |
| 2 | `ma_geometry__efficiency_20` | 0.02470 | 0.0620 |
| 3 | `ma_cross_context__vol_rank_200` | 0.01804 | 0.0204 |
| 4 | `ma_cross_context__parkinson_20` | 0.01497 | 0.0000 |
| 5 | `ma_geometry__bar_range` | 0.01483 | 0.0001 |
| 6 | `ma_cross_context__atr_change_10` | 0.01476 | 0.0542 |
| 7 | `ma_geometry__dist_min_20` | 0.01338 | 0.0000 |
| 8 | `ma_geometry__lower_wick` | 0.00970 | 0.0000 |
| 9 | `ma_geometry_ext__ribbon_width` | 0.00727 | 0.0000 |
| 10 | `ma_geometry_ext__curv_long_10` | 0.00667 | 0.0666 |
| 11 | `ma_cross_context__cusum_fill_pos_s` | 0.00585 | 0.0400 |
| 12 | `ma_cross_context__bb_width_rank_200` | 0.00435 | 0.0394 |
| 13 | `ma_cross_context__dist_high_w2` | 0.00358 | 0.0215 |
| 14 | `ma_cross_context__cusum_net_s` | 0.00353 | 0.0031 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_min_20` | 4.92 ✅ |
| `ma_cross_context__cusum_net_s` | 4.50 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 4.46 ✅ |
| `ma_geometry_ext__curv_long_10` | 3.58 ✅ |
| `ma_cross_context__vol_rank_200` | 2.93 ✅ |
| `ma_cross_context__dist_high_w2` | 2.78 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.59 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.03 ✅ |
| `ma_cross_context__pos_in_m1` | 1.65 ✅ |
| `ma_cross_context__atr_change_10` | 1.47 ✅ |
| `ma_geometry__bar_range` | 1.31 ✅ |
| `ma_geometry__efficiency_20` | 1.30 ✅ |
| `ma_cross_context__parkinson_20` | 1.29 ✅ |
| `ma_geometry__lower_wick` | 1.20 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03597, top_mi=0.0666, max_vif=4.92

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

![joint_ma_cross_context_pos_in_m1](plots/joint_ma_cross_context_pos_in_m1.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)
