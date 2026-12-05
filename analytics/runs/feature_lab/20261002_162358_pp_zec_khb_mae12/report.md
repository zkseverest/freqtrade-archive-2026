# Feature Lab: pp_zec_khb_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `ZEC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **126**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_high_w2` | 0.02322 | 0.0040 |
| 2 | `ma_geometry_ext__px_vs_xlong` | 0.01667 | 0.0071 |
| 3 | `ma_cross_context__rvol_ratio_10_50` | 0.01324 | 0.0496 |
| 4 | `ma_geometry__dist_lag1` | 0.00903 | 0.0000 |
| 5 | `ma_cross_context__atr_change_10` | 0.00861 | 0.0000 |
| 6 | `ma_geometry_ext__px_above_short_frac_20` | 0.00835 | 0.0000 |
| 7 | `ma_cross_context__range_w1` | 0.00784 | 0.0452 |
| 8 | `ma_geometry__dist_max_20` | 0.00729 | 0.0094 |
| 9 | `ma_geometry__px_vs_long_pct` | 0.00657 | 0.0000 |
| 10 | `ma_geometry__approach_gap` | 0.00592 | 0.0000 |
| 11 | `ma_geometry__bar_range` | 0.00384 | 0.0909 |
| 12 | `ma_geometry_ext__ribbon_order` | 0.00251 | 0.0230 |
| 13 | `ma_cross_context__vol_rank_200` | 0.00172 | 0.0120 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 4.74 ✅ |
| `ma_geometry__px_vs_long_pct` | 3.93 ✅ |
| `ma_geometry__dist_lag1` | 3.71 ✅ |
| `ma_geometry__dist_max_20` | 3.38 ✅ |
| `ma_cross_context__dist_high_w2` | 2.99 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 2.68 ✅ |
| `ma_geometry_ext__ribbon_order` | 2.54 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.26 ✅ |
| `ma_cross_context__atr_change_10` | 1.98 ✅ |
| `ma_cross_context__vol_rank_200` | 1.76 ✅ |
| `ma_cross_context__range_w1` | 1.52 ✅ |
| `ma_geometry__bar_range` | 1.10 ✅ |
| `ma_geometry__approach_gap` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.02322, top_mi=0.0909, max_vif=4.74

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

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)

![joint_ma_geometry_ext_px_vs_xlong](plots/joint_ma_geometry_ext_px_vs_xlong.png)
