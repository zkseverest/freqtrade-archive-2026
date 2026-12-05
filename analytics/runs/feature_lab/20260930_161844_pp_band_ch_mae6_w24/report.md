# Feature Lab: pp_band_ch_mae6_w24

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **97**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_low_w2` | 0.03604 | 0.0288 |
| 2 | `ma_geometry__upper_wick` | 0.01622 | 0.0000 |
| 3 | `ma_cross_context__rvol_ratio_10_50` | 0.01308 | 0.0202 |
| 4 | `ma_cross_context__bb_width_20` | 0.00782 | 0.0198 |
| 5 | `ma_geometry__dist_acc` | 0.00746 | 0.0222 |
| 6 | `ma_geometry__dist_lag5` | 0.00712 | 0.0471 |
| 7 | `ma_geometry__slope_short_r2_10` | 0.00658 | 0.0327 |
| 8 | `ma_geometry__dist_std_20` | 0.00620 | 0.0148 |
| 9 | `ma_cross_context__atr_change_10` | 0.00617 | 0.0247 |
| 10 | `ma_cross_context__vol_x_adx` | 0.00603 | 0.0272 |
| 11 | `ma_cross_context__gap_low_w1_m1` | 0.00508 | 0.0008 |
| 12 | `ma_cross_context__pos_in_w2` | 0.00502 | 0.0495 |
| 13 | `ma_geometry__slope_short_10` | 0.00478 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w2` | 3.18 ✅ |
| `ma_cross_context__dist_low_w2` | 3.05 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.08 ✅ |
| `ma_cross_context__atr_change_10` | 2.05 ✅ |
| `ma_geometry__dist_std_20` | 1.47 ✅ |
| `ma_geometry__dist_lag5` | 1.44 ✅ |
| `ma_geometry__slope_short_10` | 1.42 ✅ |
| `ma_cross_context__vol_x_adx` | 1.39 ✅ |
| `ma_cross_context__bb_width_20` | 1.37 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.36 ✅ |
| `ma_geometry__dist_acc` | 1.18 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.16 ✅ |
| `ma_geometry__upper_wick` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.03604, top_mi=0.0495, max_vif=3.18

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

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
