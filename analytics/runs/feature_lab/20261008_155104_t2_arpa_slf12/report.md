# Feature Lab: t2_arpa_slf12

**Target:** `ma_cross_stop_survival` {'horizon': 12, 'sl_mult': 1.0, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `ARPA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__atr_ratio_7_28` | 0.01929 | 0.0047 |
| 2 | `ma_cross_context__di_ratio` | 0.01089 | 0.0094 |
| 3 | `ma_geometry__slope_long_r2_20` | 0.01043 | 0.0161 |
| 4 | `ma_geometry__dist_lag5` | 0.00553 | 0.0271 |
| 5 | `ma_geometry__px_vs_short_pct` | 0.00453 | 0.0269 |
| 6 | `ma_cross_context__adx_change_1` | 0.00440 | 0.0009 |
| 7 | `ma_geometry__efficiency_20` | 0.00425 | 0.0108 |
| 8 | `ma_cross_context__bars_since_high_w1` | 0.00405 | 0.0032 |
| 9 | `ma_geometry_ext__slope_short_std_20` | 0.00399 | 0.0018 |
| 10 | `ma_geometry__dist_std_20` | 0.00314 | 0.0124 |
| 11 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00239 | 0.0231 |
| 12 | `ma_cross_context__adx_28` | 0.00225 | 0.0104 |
| 13 | `ma_geometry__n_cross_100` | 0.00207 | 0.0123 |
| 14 | `ma_cross_context__cusum_flips_96` | 0.00183 | 0.0072 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_std_20` | 2.88 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 2.73 ✅ |
| `ma_geometry__px_vs_short_pct` | 1.85 ✅ |
| `ma_geometry__dist_lag5` | 1.61 ✅ |
| `ma_cross_context__adx_28` | 1.45 ✅ |
| `ma_cross_context__di_ratio` | 1.43 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.39 ✅ |
| `ma_cross_context__adx_change_1` | 1.31 ✅ |
| `ma_geometry__n_cross_100` | 1.28 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.27 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.16 ✅ |
| `ma_geometry__efficiency_20` | 1.15 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.15 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01929, top_mi=0.0271, max_vif=2.88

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

![joint_ma_cross_context_di_ratio](plots/joint_ma_cross_context_di_ratio.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
