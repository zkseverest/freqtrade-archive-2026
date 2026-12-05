# Feature Lab: t2_fil_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `FIL/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **92**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.02829 | 0.0092 |
| 2 | `ma_cross_context__bb_width_rank_200` | 0.02370 | 0.0226 |
| 3 | `ma_geometry__lower_wick` | 0.02148 | 0.0243 |
| 4 | `ma_geometry__body_to_range` | 0.01633 | 0.0000 |
| 5 | `ma_cross_context__adx_14` | 0.01221 | 0.0095 |
| 6 | `ma_geometry__slope_short_r2_10` | 0.00911 | 0.0047 |
| 7 | `ma_cross_context__di_minus` | 0.00828 | 0.0054 |
| 8 | `ma_geometry__upper_wick` | 0.00768 | 0.0043 |
| 9 | `ma_geometry__slope_long_r2_20` | 0.00746 | 0.0000 |
| 10 | `ma_geometry__bar_range` | 0.00669 | 0.0000 |
| 11 | `ma_cross_context__rvol_ratio_10_50` | 0.00667 | 0.0443 |
| 12 | `ma_geometry__approach_gap` | 0.00525 | 0.0000 |
| 13 | `ma_cross_context__gap_high_w1_m1` | 0.00453 | 0.0140 |
| 14 | `ma_geometry__slope_long_3` | 0.00420 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__bar_range` | 6.08 ⚠️ |
| `ma_geometry__lower_wick` | 4.77 ✅ |
| `ma_geometry__body_to_range` | 4.10 ✅ |
| `ma_geometry__upper_wick` | 3.14 ✅ |
| `ma_cross_context__di_minus` | 2.26 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.07 ✅ |
| `ma_geometry__slope_long_3` | 1.63 ✅ |
| `ma_cross_context__adx_14` | 1.44 ✅ |
| `ma_cross_context__parkinson_20` | 1.39 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.39 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.27 ✅ |
| `ma_geometry__approach_gap` | 1.25 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.17 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.16 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02829, top_mi=0.0443, max_vif=6.08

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
