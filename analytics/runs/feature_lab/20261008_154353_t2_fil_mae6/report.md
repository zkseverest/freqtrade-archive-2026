# Feature Lab: t2_fil_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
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
| 1 | `ma_cross_context__adx_28` | 0.02406 | 0.0400 |
| 2 | `ma_cross_context__pos_in_m1` | 0.01058 | 0.0037 |
| 3 | `ma_geometry__upper_wick` | 0.00879 | 0.0000 |
| 4 | `ma_geometry__lower_wick` | 0.00602 | 0.0126 |
| 5 | `ma_cross_context__gap_high_w1_m1` | 0.00408 | 0.0721 |
| 6 | `ma_cross_context__dist_high_w2` | 0.00383 | 0.0017 |
| 7 | `ma_cross_context__cusum_align_f_s` | 0.00347 | 0.0378 |
| 8 | `ma_geometry__dist_lag5` | 0.00330 | 0.0000 |
| 9 | `ma_geometry__dist_max_20` | 0.00256 | 0.0000 |
| 10 | `ma_geometry__slope_short_streak` | 0.00180 | 0.0000 |
| 11 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00169 | 0.0343 |
| 12 | `ma_geometry__slope_long_20` | 0.00151 | 0.0000 |
| 13 | `ma_cross_context__cusum_fill_pos_f` | 0.00130 | 0.0096 |
| 14 | `ma_cross_context__bb_width_20` | 0.00101 | 0.0095 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_20` | 7.22 ⚠️ |
| `ma_geometry__dist_lag5` | 4.07 ✅ |
| `ma_geometry__dist_max_20` | 4.06 ✅ |
| `ma_geometry__slope_short_streak` | 3.06 ✅ |
| `ma_cross_context__pos_in_m1` | 2.72 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 2.64 ✅ |
| `ma_cross_context__dist_high_w2` | 2.33 ✅ |
| `ma_cross_context__adx_28` | 1.60 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.26 ✅ |
| `ma_cross_context__bb_width_20` | 1.19 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.17 ✅ |
| `ma_geometry__lower_wick` | 1.10 ✅ |
| `ma_geometry__upper_wick` | 1.08 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02406, top_mi=0.0721, max_vif=7.22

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

![joint_ma_cross_context_adx_28](plots/joint_ma_cross_context_adx_28.png)

![joint_ma_cross_context_pos_in_m1](plots/joint_ma_cross_context_pos_in_m1.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
