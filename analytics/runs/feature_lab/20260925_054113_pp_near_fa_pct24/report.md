# Feature Lab: pp_near_fa_pct24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'pct', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **97**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_rank_200` | 0.02243 | 0.1823 |
| 2 | `ma_geometry__efficiency_20` | 0.01195 | 0.0367 |
| 3 | `ma_cross_context__adx_slope_5` | 0.00854 | 0.0346 |
| 4 | `ma_geometry__body_to_range` | 0.00784 | 0.0287 |
| 5 | `ma_cross_context__rvol_ratio_10_50` | 0.00703 | 0.0447 |
| 6 | `ma_geometry__dist_pct` | 0.00703 | 0.0397 |
| 7 | `ma_cross_context__range_m1_over_w1` | 0.00596 | 0.0778 |
| 8 | `ma_cross_context__cusum_align_f_s` | 0.00595 | 0.0078 |
| 9 | `ma_geometry__bar_range` | 0.00591 | 0.0127 |
| 10 | `ma_geometry__dist_lag5` | 0.00549 | 0.0147 |
| 11 | `ma_cross_context__gap_low_w1_m1` | 0.00421 | 0.0692 |
| 12 | `ma_cross_context__expansion_age` | 0.00396 | 0.0335 |
| 13 | `ma_cross_context__atr_change_10` | 0.00391 | 0.0335 |
| 14 | `ma_cross_context__pos_in_m1` | 0.00373 | 0.0377 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_m1` | 3.40 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 3.02 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.09 ✅ |
| `ma_cross_context__atr_change_10` | 1.98 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.95 ✅ |
| `ma_cross_context__vol_rank_200` | 1.68 ✅ |
| `ma_geometry__dist_pct` | 1.59 ✅ |
| `ma_geometry__dist_lag5` | 1.54 ✅ |
| `ma_geometry__bar_range` | 1.33 ✅ |
| `ma_cross_context__expansion_age` | 1.22 ✅ |
| `ma_geometry__body_to_range` | 1.19 ✅ |
| `ma_cross_context__adx_slope_5` | 1.12 ✅ |
| `ma_geometry__efficiency_20` | 1.10 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02243, top_mi=0.1823, max_vif=3.40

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

![joint_ma_cross_context_adx_slope_5](plots/joint_ma_cross_context_adx_slope_5.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)
