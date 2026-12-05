# Feature Lab: pp_hbar_fa_mae24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__atr_ratio_7_28` | 0.01182 | 0.0041 |
| 2 | `ma_cross_context__dist_high_w2` | 0.00739 | 0.0297 |
| 3 | `ma_geometry__body_to_range` | 0.00723 | 0.0309 |
| 4 | `ma_geometry__dist_z_50` | 0.00667 | 0.0587 |
| 5 | `ma_cross_context__dist_low_m1` | 0.00527 | 0.0223 |
| 6 | `ma_geometry__lower_wick` | 0.00449 | 0.0207 |
| 7 | `ma_geometry__dist_max_20` | 0.00417 | 0.0000 |
| 8 | `ma_cross_context__di_minus` | 0.00351 | 0.0440 |
| 9 | `ma_cross_context__cusum_fill_pos_s` | 0.00348 | 0.0090 |
| 10 | `ma_cross_context__bb_width_20` | 0.00292 | 0.0267 |
| 11 | `ma_cross_context__range_m1_over_w1` | 0.00289 | 0.0202 |
| 12 | `ma_cross_context__cusum_flips_96` | 0.00269 | 0.0424 |
| 13 | `ma_cross_context__gap_low_w1_m1` | 0.00248 | 0.0002 |
| 14 | `ma_geometry__dist_std_20` | 0.00247 | 0.0210 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_low_m1` | 7.71 ⚠️ |
| `ma_cross_context__gap_low_w1_m1` | 7.68 ⚠️ |
| `ma_geometry__dist_max_20` | 2.81 ✅ |
| `ma_geometry__dist_z_50` | 2.14 ✅ |
| `ma_cross_context__dist_high_w2` | 1.94 ✅ |
| `ma_geometry__dist_std_20` | 1.92 ✅ |
| `ma_cross_context__di_minus` | 1.68 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.50 ✅ |
| `ma_geometry__lower_wick` | 1.47 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.43 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.40 ✅ |
| `ma_geometry__body_to_range` | 1.24 ✅ |
| `ma_cross_context__bb_width_20` | 1.23 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01182, top_mi=0.0587, max_vif=7.71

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

![joint_ma_cross_context_atr_ratio_7_28](plots/joint_ma_cross_context_atr_ratio_7_28.png)

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)
