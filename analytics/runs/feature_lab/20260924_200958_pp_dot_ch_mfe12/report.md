# Feature Lab: pp_dot_ch_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__adx_slope_5` | 0.01542 | 0.0277 |
| 2 | `ma_geometry__body` | 0.01431 | 0.0000 |
| 3 | `ma_cross_context__adx_28` | 0.01094 | 0.0816 |
| 4 | `ma_geometry_ext__curv_short_5` | 0.00984 | 0.0000 |
| 5 | `ma_cross_context__cusum_bars_since_f` | 0.00886 | 0.0088 |
| 6 | `ma_cross_context__dist_low_m1` | 0.00666 | 0.0267 |
| 7 | `ma_geometry__lower_wick` | 0.00559 | 0.0398 |
| 8 | `ma_geometry__dist` | 0.00461 | 0.0000 |
| 9 | `ma_cross_context__atr_ratio_7_28` | 0.00439 | 0.0116 |
| 10 | `ma_cross_context__adx_rank_200` | 0.00328 | 0.0361 |
| 11 | `ma_geometry_ext__xlong_slope_20` | 0.00276 | 0.0317 |
| 12 | `ma_geometry__n_cross_100` | 0.00235 | 0.0000 |
| 13 | `ma_geometry_ext__ribbon_order` | 0.00188 | 0.0452 |
| 14 | `ma_cross_context__dist_low_w2` | 0.00137 | 0.0123 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__xlong_slope_20` | 2.49 ✅ |
| `ma_cross_context__dist_low_m1` | 2.44 ✅ |
| `ma_cross_context__dist_low_w2` | 2.41 ✅ |
| `ma_geometry_ext__ribbon_order` | 2.30 ✅ |
| `ma_geometry__dist` | 2.26 ✅ |
| `ma_cross_context__adx_28` | 2.01 ✅ |
| `ma_geometry_ext__curv_short_5` | 2.00 ✅ |
| `ma_cross_context__adx_slope_5` | 1.64 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.53 ✅ |
| `ma_cross_context__adx_rank_200` | 1.42 ✅ |
| `ma_geometry__body` | 1.25 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.18 ✅ |
| `ma_geometry__lower_wick` | 1.15 ✅ |
| `ma_geometry__n_cross_100` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01542, top_mi=0.0816, max_vif=2.49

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

![joint_ma_cross_context_adx_slope_5](plots/joint_ma_cross_context_adx_slope_5.png)

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)
