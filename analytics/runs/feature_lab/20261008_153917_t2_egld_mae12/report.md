# Feature Lab: t2_egld_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `EGLD/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__bb_width_20` | 0.02791 | 0.0222 |
| 2 | `ma_geometry_ext__bars_to_cross_est` | 0.01892 | 0.0318 |
| 3 | `ma_cross_context__bb_width_rank_200` | 0.01477 | 0.0176 |
| 4 | `ma_geometry__slope_short_10` | 0.01433 | 0.0095 |
| 5 | `ma_cross_context__cusum_fill_neg_f` | 0.01130 | 0.0176 |
| 6 | `ma_cross_context__vol_rank_200` | 0.00997 | 0.0208 |
| 7 | `ma_cross_context__rvol_ratio_10_50` | 0.00930 | 0.0402 |
| 8 | `ma_cross_context__parkinson_20` | 0.00878 | 0.0043 |
| 9 | `ma_cross_context__pos_in_w1` | 0.00768 | 0.0733 |
| 10 | `ma_cross_context__pos_in_m1` | 0.00634 | 0.0041 |
| 11 | `ma_geometry__bar_range` | 0.00631 | 0.0359 |
| 12 | `ma_cross_context__atr_ratio_7_28` | 0.00469 | 0.0221 |
| 13 | `ma_geometry__slope_long_3` | 0.00420 | 0.0000 |
| 14 | `ma_geometry_ext__dist_curv_10` | 0.00399 | 0.0455 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 7.04 ⚠️ |
| `ma_cross_context__parkinson_20` | 5.49 ⚠️ |
| `ma_cross_context__bb_width_rank_200` | 3.99 ✅ |
| `ma_geometry_ext__dist_curv_10` | 3.49 ✅ |
| `ma_cross_context__vol_rank_200` | 3.37 ✅ |
| `ma_geometry__slope_long_3` | 2.88 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.46 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 2.46 ✅ |
| `ma_cross_context__pos_in_w1` | 2.38 ✅ |
| `ma_geometry__slope_short_10` | 1.82 ✅ |
| `ma_cross_context__pos_in_m1` | 1.38 ✅ |
| `ma_geometry__bar_range` | 1.23 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.19 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02791, top_mi=0.0733, max_vif=7.04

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

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_geometry_ext_bars_to_cross_est](plots/joint_ma_geometry_ext_bars_to_cross_est.png)
