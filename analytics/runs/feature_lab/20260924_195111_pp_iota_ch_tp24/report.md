# Feature Lab: pp_iota_ch_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 20, 'long': 100, 'kind': 'wma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.01912 | 0.0000 |
| 2 | `ma_cross_context__dist_high_w2` | 0.01365 | 0.0247 |
| 3 | `ma_geometry__dist_lag5` | 0.01269 | 0.0247 |
| 4 | `ma_geometry__slope_long_3` | 0.00971 | 0.0228 |
| 5 | `ma_cross_context__squeeze_age` | 0.00936 | 0.0035 |
| 6 | `ma_geometry__dist_std_20` | 0.00702 | 0.0271 |
| 7 | `ma_cross_context__cusum_align_f_s` | 0.00634 | 0.0347 |
| 8 | `ma_geometry__dist_z_50` | 0.00633 | 0.0253 |
| 9 | `ma_geometry_ext__xlong_slope_20` | 0.00560 | 0.0333 |
| 10 | `ma_geometry__body_to_range` | 0.00558 | 0.0111 |
| 11 | `ma_cross_context__atr_ratio_7_28` | 0.00494 | 0.0127 |
| 12 | `ma_geometry__slope_short_streak` | 0.00416 | 0.0000 |
| 13 | `ma_cross_context__rvol_ratio_10_50` | 0.00354 | 0.0000 |
| 14 | `ma_cross_context__adx_14` | 0.00344 | 0.0220 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag5` | 7.44 ⚠️ |
| `ma_geometry__dist_z_50` | 3.91 ✅ |
| `ma_geometry__slope_short_streak` | 3.50 ✅ |
| `ma_geometry__slope_long_3` | 3.48 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 2.05 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.02 ✅ |
| `ma_cross_context__dist_high_w2` | 2.02 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.78 ✅ |
| `ma_geometry__dist_std_20` | 1.58 ✅ |
| `ma_cross_context__adx_14` | 1.52 ✅ |
| `ma_cross_context__squeeze_age` | 1.22 ✅ |
| `ma_cross_context__parkinson_20` | 1.16 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.04 ✅ |
| `ma_geometry__body_to_range` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01912, top_mi=0.0347, max_vif=7.44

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_dist_lag5](plots/joint_ma_geometry_dist_lag5.png)
