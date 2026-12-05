# Feature Lab: t2_fil_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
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
| 1 | `ma_cross_context__dist_low_m1` | 0.02155 | 0.0255 |
| 2 | `ma_cross_context__parkinson_20` | 0.00653 | 0.0170 |
| 3 | `ma_cross_context__cusum_align_f_s` | 0.00645 | 0.0368 |
| 4 | `ma_cross_context__dist_high_w2` | 0.00643 | 0.0215 |
| 5 | `ma_geometry__body_to_range` | 0.00550 | 0.0175 |
| 6 | `ma_geometry__dist_lag5` | 0.00536 | 0.0000 |
| 7 | `ma_cross_context__cusum_fill_neg_f` | 0.00450 | 0.0230 |
| 8 | `ma_cross_context__rvol_ratio_10_50` | 0.00444 | 0.0034 |
| 9 | `ma_geometry__dist_max_20` | 0.00417 | 0.0082 |
| 10 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00391 | 0.0208 |
| 11 | `ma_cross_context__di_ratio` | 0.00387 | 0.0060 |
| 12 | `ma_cross_context__dist_low_w2` | 0.00358 | 0.0462 |
| 13 | `ma_geometry_ext__atr_vs_dist` | 0.00352 | 0.0058 |
| 14 | `ma_geometry_ext__px_vs_mid` | 0.00258 | 0.0323 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 7.84 ⚠️ |
| `ma_cross_context__di_ratio` | 4.29 ✅ |
| `ma_geometry__dist_lag5` | 3.51 ✅ |
| `ma_geometry__dist_max_20` | 2.24 ✅ |
| `ma_cross_context__dist_low_w2` | 2.16 ✅ |
| `ma_cross_context__dist_low_m1` | 1.80 ✅ |
| `ma_cross_context__dist_high_w2` | 1.50 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.49 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.29 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.24 ✅ |
| `ma_geometry__body_to_range` | 1.20 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.15 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.15 ✅ |
| `ma_cross_context__parkinson_20` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02155, top_mi=0.0462, max_vif=7.84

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

![joint_ma_cross_context_cusum_align_f_s](plots/joint_ma_cross_context_cusum_align_f_s.png)

![joint_ma_cross_context_dist_low_m1](plots/joint_ma_cross_context_dist_low_m1.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)
