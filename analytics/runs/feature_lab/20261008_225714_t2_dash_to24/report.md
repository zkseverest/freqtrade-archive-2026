# Feature Lab: t2_dash_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `DASH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.04347 | 0.0232 |
| 2 | `ma_geometry__lower_wick` | 0.01807 | 0.0189 |
| 3 | `ma_geometry__bar_range` | 0.01719 | 0.0305 |
| 4 | `ma_cross_context__bars_since_high_w1` | 0.01238 | 0.0308 |
| 5 | `ma_cross_context__adx_14` | 0.00966 | 0.0282 |
| 6 | `ma_geometry__prev_state_len` | 0.00697 | 0.0000 |
| 7 | `ma_geometry__upper_wick` | 0.00645 | 0.0000 |
| 8 | `ma_geometry__body` | 0.00489 | 0.0107 |
| 9 | `ma_cross_context__di_ratio` | 0.00475 | 0.0177 |
| 10 | `ma_cross_context__squeeze_age` | 0.00469 | 0.0782 |
| 11 | `ma_cross_context__gap_high_w1_m1` | 0.00430 | 0.0196 |
| 12 | `ma_geometry__dist_z_50` | 0.00411 | 0.0000 |
| 13 | `ma_cross_context__cusum_fill_neg_f` | 0.00388 | 0.0116 |
| 14 | `ma_cross_context__pos_in_m1` | 0.00204 | 0.0035 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_m1` | 3.48 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 3.05 ✅ |
| `ma_cross_context__di_ratio` | 2.47 ✅ |
| `ma_geometry__dist_z_50` | 2.42 ✅ |
| `ma_geometry__body` | 1.96 ✅ |
| `ma_geometry__lower_wick` | 1.36 ✅ |
| `ma_geometry__bar_range` | 1.35 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.28 ✅ |
| `ma_cross_context__adx_14` | 1.26 ✅ |
| `ma_geometry__upper_wick` | 1.22 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.19 ✅ |
| `ma_cross_context__squeeze_age` | 1.15 ✅ |
| `ma_cross_context__parkinson_20` | 1.14 ✅ |
| `ma_geometry__prev_state_len` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04347, top_mi=0.0782, max_vif=3.48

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

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
