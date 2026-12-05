# Feature Lab: t3_btc_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `BTC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.05158 | 0.0042 |
| 2 | `ma_cross_context__adx_slope_5` | 0.02188 | 0.0281 |
| 3 | `ma_geometry__dist_min_20` | 0.01524 | 0.0069 |
| 4 | `ma_cross_context__cusum_bars_since_s` | 0.01465 | 0.0172 |
| 5 | `ma_cross_context__di_plus` | 0.01371 | 0.0124 |
| 6 | `ma_geometry_ext__ribbon_width` | 0.00975 | 0.0610 |
| 7 | `ma_geometry_ext__curv_long_10` | 0.00903 | 0.0602 |
| 8 | `ma_geometry__efficiency_20` | 0.00871 | 0.0000 |
| 9 | `ma_geometry__slope_short_r2_10` | 0.00847 | 0.0000 |
| 10 | `ma_geometry__body_to_range` | 0.00808 | 0.0000 |
| 11 | `ma_geometry__dist_acc` | 0.00752 | 0.0000 |
| 12 | `ma_geometry__dist_std_20` | 0.00720 | 0.0000 |
| 13 | `ma_cross_context__bb_width_rank_200` | 0.00699 | 0.0271 |
| 14 | `ma_cross_context__cusum_rate_96` | 0.00647 | 0.0356 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_min_20` | 2.75 ✅ |
| `ma_geometry__dist_std_20` | 2.75 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.98 ✅ |
| `ma_cross_context__di_plus` | 1.69 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.67 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.61 ✅ |
| `ma_cross_context__parkinson_20` | 1.45 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.44 ✅ |
| `ma_geometry__efficiency_20` | 1.40 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.31 ✅ |
| `ma_geometry__dist_acc` | 1.27 ✅ |
| `ma_cross_context__adx_slope_5` | 1.25 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.14 ✅ |
| `ma_geometry__body_to_range` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.05158, top_mi=0.0610, max_vif=2.75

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_dist_min_20](plots/joint_ma_geometry_dist_min_20.png)
