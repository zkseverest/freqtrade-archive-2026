# Feature Lab: pp_bch_fa_mae4

**Target:** `ma_cross_quality` {'horizon': 4, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_geometry__efficiency_20` | 0.01265 | 0.0000 |
| 2 | `ma_cross_context__parkinson_20` | 0.01243 | 0.0060 |
| 3 | `ma_geometry__close_pos_in_bar` | 0.00790 | 0.0000 |
| 4 | `ma_cross_context__bb_width_rank_200` | 0.00710 | 0.0424 |
| 5 | `ma_cross_context__dist_high_m1` | 0.00710 | 0.0073 |
| 6 | `ma_cross_context__rvol_ratio_10_50` | 0.00668 | 0.0288 |
| 7 | `ma_geometry__upper_wick` | 0.00571 | 0.0052 |
| 8 | `ma_cross_context__dist_low_w1` | 0.00525 | 0.0245 |
| 9 | `ma_geometry__body` | 0.00402 | 0.0000 |
| 10 | `ma_cross_context__dist_high_w1` | 0.00391 | 0.0279 |
| 11 | `ma_cross_context__vol_x_adx` | 0.00389 | 0.0047 |
| 12 | `ma_cross_context__bb_pos_20` | 0.00369 | 0.0151 |
| 13 | `ma_geometry__dist_std_20` | 0.00364 | 0.0000 |
| 14 | `ma_geometry_ext__ribbon_width` | 0.00296 | 0.0328 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__body` | 4.71 ✅ |
| `ma_cross_context__bb_pos_20` | 3.48 ✅ |
| `ma_geometry__close_pos_in_bar` | 2.95 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.60 ✅ |
| `ma_cross_context__vol_x_adx` | 2.29 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.12 ✅ |
| `ma_cross_context__dist_high_w1` | 1.80 ✅ |
| `ma_cross_context__dist_low_w1` | 1.68 ✅ |
| `ma_geometry__dist_std_20` | 1.65 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.63 ✅ |
| `ma_cross_context__parkinson_20` | 1.59 ✅ |
| `ma_geometry__upper_wick` | 1.49 ✅ |
| `ma_geometry__efficiency_20` | 1.45 ✅ |
| `ma_cross_context__dist_high_m1` | 1.29 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01265, top_mi=0.0424, max_vif=4.71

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

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)
