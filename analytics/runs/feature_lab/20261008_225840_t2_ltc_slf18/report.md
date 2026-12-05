# Feature Lab: t2_ltc_slf18

**Target:** `ma_cross_stop_survival` {'horizon': 18, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `LTC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_rank_200` | 0.04879 | 0.0294 |
| 2 | `ma_geometry__dist_pct_rank_200` | 0.01003 | 0.0132 |
| 3 | `ma_geometry__dist_z_50` | 0.00785 | 0.0000 |
| 4 | `ma_geometry__upper_wick` | 0.00728 | 0.0219 |
| 5 | `ma_cross_context__cusum_fill_neg_f` | 0.00508 | 0.0302 |
| 6 | `ma_geometry__n_cross_100` | 0.00410 | 0.0000 |
| 7 | `ma_cross_context__cusum_flips_96` | 0.00300 | 0.0061 |
| 8 | `ma_geometry__efficiency_20` | 0.00253 | 0.0000 |
| 9 | `ma_cross_context__vol_rank_200` | 0.00241 | 0.0219 |
| 10 | `ma_geometry_ext__curv_short_5` | 0.00220 | 0.0000 |
| 11 | `ma_geometry__slope_agree` | 0.00197 | 0.0000 |
| 12 | `ma_geometry_ext__dist_curv_10` | 0.00192 | 0.0132 |
| 13 | `ma_geometry__dist_max_20` | 0.00052 | 0.0000 |
| 14 | `ma_geometry__slope_long_5` | 0.00048 | 0.0446 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__dist_curv_10` | 4.49 ✅ |
| `ma_geometry_ext__curv_short_5` | 4.49 ✅ |
| `ma_geometry__slope_long_5` | 3.26 ✅ |
| `ma_geometry__dist_max_20` | 2.96 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.46 ✅ |
| `ma_cross_context__vol_rank_200` | 2.23 ✅ |
| `ma_geometry__dist_z_50` | 2.08 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.46 ✅ |
| `ma_geometry__efficiency_20` | 1.24 ✅ |
| `ma_geometry__slope_agree` | 1.22 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.13 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.11 ✅ |
| `ma_geometry__n_cross_100` | 1.11 ✅ |
| `ma_geometry__upper_wick` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04879, top_mi=0.0446, max_vif=4.49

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

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_geometry_dist_pct_rank_200](plots/joint_ma_geometry_dist_pct_rank_200.png)

![joint_ma_geometry_dist_z_50](plots/joint_ma_geometry_dist_z_50.png)
