# Feature Lab: pp_band_fa_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 1.5, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__bar_range` | 0.02745 | 0.0000 |
| 2 | `ma_geometry__slope_long_20` | 0.01008 | 0.0000 |
| 3 | `ma_geometry__bar_above_long` | 0.00637 | 0.0000 |
| 4 | `ma_geometry_ext__mid_vs_long` | 0.00591 | 0.0075 |
| 5 | `ma_cross_context__cusum_rate_96` | 0.00417 | 0.0238 |
| 6 | `ma_geometry__body` | 0.00329 | 0.0000 |
| 7 | `ma_cross_context__dist_low_m1` | 0.00298 | 0.0001 |
| 8 | `ma_geometry__dist_max_20` | 0.00273 | 0.0000 |
| 9 | `ma_cross_context__cusum_net_f` | 0.00264 | 0.0030 |
| 10 | `ma_cross_context__parkinson_20` | 0.00252 | 0.0394 |
| 11 | `ma_geometry__slope_long_r2_20` | 0.00245 | 0.0077 |
| 12 | `ma_cross_context__adx_28` | 0.00239 | 0.0076 |
| 13 | `ma_geometry__dist_z_50` | 0.00221 | 0.0000 |
| 14 | `ma_geometry_ext__xlong_slope_20` | 0.00212 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__xlong_slope_20` | 5.60 ⚠️ |
| `ma_geometry__slope_long_20` | 4.21 ✅ |
| `ma_geometry__dist_z_50` | 4.14 ✅ |
| `ma_geometry__dist_max_20` | 2.65 ✅ |
| `ma_geometry__bar_above_long` | 2.14 ✅ |
| `ma_cross_context__dist_low_m1` | 1.53 ✅ |
| `ma_geometry_ext__mid_vs_long` | 1.50 ✅ |
| `ma_geometry__body` | 1.48 ✅ |
| `ma_cross_context__adx_28` | 1.41 ✅ |
| `ma_cross_context__cusum_net_f` | 1.40 ✅ |
| `ma_cross_context__parkinson_20` | 1.21 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.17 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.04 ✅ |
| `ma_geometry__bar_range` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02745, top_mi=0.0394, max_vif=5.60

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

![joint_ma_geometry_bar_above_long](plots/joint_ma_geometry_bar_above_long.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_slope_long_20](plots/joint_ma_geometry_slope_long_20.png)
