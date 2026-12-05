# Feature Lab: t2_doge_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `DOGE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_high_w2` | 0.01083 | 0.0572 |
| 2 | `ma_geometry_ext__slope_rank_short_100` | 0.00821 | 0.0424 |
| 3 | `ma_geometry__dist_std_20` | 0.00669 | 0.0247 |
| 4 | `ma_cross_context__bars_since_low_w1` | 0.00639 | 0.0687 |
| 5 | `ma_geometry__dist` | 0.00617 | 0.0504 |
| 6 | `ma_cross_context__di_ratio` | 0.00612 | 0.0729 |
| 7 | `ma_geometry__slope_long_r2_20` | 0.00587 | 0.0215 |
| 8 | `ma_cross_context__cusum_fill_neg_s` | 0.00509 | 0.0087 |
| 9 | `ma_cross_context__squeeze_age` | 0.00488 | 0.0179 |
| 10 | `ma_geometry_ext__px_vs_xlong` | 0.00486 | 0.0240 |
| 11 | `ma_cross_context__adx_14` | 0.00358 | 0.0067 |
| 12 | `ma_cross_context__cusum_net_f` | 0.00264 | 0.0064 |
| 13 | `ma_cross_context__adx_fast_slow` | 0.00203 | 0.0184 |
| 14 | `ma_cross_context__parkinson_20` | 0.00135 | 0.0028 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 3.77 ✅ |
| `ma_geometry_ext__slope_rank_short_100` | 3.70 ✅ |
| `ma_geometry__dist` | 3.36 ✅ |
| `ma_cross_context__di_ratio` | 3.20 ✅ |
| `ma_cross_context__dist_high_w2` | 2.88 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.53 ✅ |
| `ma_cross_context__adx_14` | 1.47 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.31 ✅ |
| `ma_cross_context__squeeze_age` | 1.29 ✅ |
| `ma_geometry__dist_std_20` | 1.29 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.28 ✅ |
| `ma_cross_context__parkinson_20` | 1.23 ✅ |
| `ma_cross_context__cusum_net_f` | 1.19 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01083, top_mi=0.0729, max_vif=3.77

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

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)

![joint_ma_geometry_ext_slope_rank_short_100](plots/joint_ma_geometry_ext_slope_rank_short_100.png)
