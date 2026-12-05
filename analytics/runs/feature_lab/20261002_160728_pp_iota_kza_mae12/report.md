# Feature Lab: pp_iota_kza_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **95**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.01625 | 0.0317 |
| 2 | `ma_geometry__dist_lag1` | 0.00916 | 0.0282 |
| 3 | `ma_geometry__efficiency_20` | 0.00879 | 0.0288 |
| 4 | `ma_geometry__slope_long_5` | 0.00847 | 0.0035 |
| 5 | `ma_cross_context__cusum_bars_since_s` | 0.00779 | 0.0098 |
| 6 | `ma_geometry__close_pos_in_bar` | 0.00581 | 0.0099 |
| 7 | `ma_geometry__upper_wick` | 0.00442 | 0.0078 |
| 8 | `ma_geometry__dist_min_20` | 0.00438 | 0.0189 |
| 9 | `ma_geometry__body_to_range` | 0.00352 | 0.0172 |
| 10 | `ma_geometry__dist_pct` | 0.00345 | 0.0526 |
| 11 | `ma_cross_context__vol_x_adx` | 0.00310 | 0.0233 |
| 12 | `ma_geometry_ext__ribbon_width` | 0.00269 | 0.0218 |
| 13 | `ma_geometry__slope_long_r2_20` | 0.00178 | 0.0091 |
| 14 | `ma_cross_context__squeeze_age` | 0.00177 | 0.0027 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag1` | 3.32 ✅ |
| `ma_geometry__close_pos_in_bar` | 2.93 ✅ |
| `ma_geometry__dist_pct` | 2.35 ✅ |
| `ma_geometry__slope_long_5` | 2.20 ✅ |
| `ma_cross_context__vol_x_adx` | 1.75 ✅ |
| `ma_geometry__dist_min_20` | 1.73 ✅ |
| `ma_geometry__upper_wick` | 1.66 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.53 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.48 ✅ |
| `ma_geometry__body_to_range` | 1.33 ✅ |
| `ma_cross_context__parkinson_20` | 1.26 ✅ |
| `ma_cross_context__squeeze_age` | 1.20 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.14 ✅ |
| `ma_geometry__efficiency_20` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01625, top_mi=0.0526, max_vif=3.32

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

![joint_ma_geometry_dist_lag1](plots/joint_ma_geometry_dist_lag1.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)
