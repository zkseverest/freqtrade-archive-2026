# Feature Lab: t2_arpa_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 1.0, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 5, 'long': 20, 'kind': 'ema'}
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
| 1 | `ma_geometry__efficiency_20` | 0.01056 | 0.0168 |
| 2 | `ma_cross_context__di_plus` | 0.00956 | 0.0044 |
| 3 | `ma_cross_context__adx_14` | 0.00489 | 0.0028 |
| 4 | `ma_geometry__dist_lag5` | 0.00484 | 0.0289 |
| 5 | `ma_cross_context__cusum_flips_96` | 0.00475 | 0.0043 |
| 6 | `ma_geometry__close_pos_in_bar` | 0.00388 | 0.0043 |
| 7 | `ma_geometry__slope_short_r2_10` | 0.00339 | 0.0230 |
| 8 | `ma_cross_context__atr_change_10` | 0.00337 | 0.0083 |
| 9 | `ma_cross_context__range_w1` | 0.00323 | 0.0134 |
| 10 | `ma_geometry__dist_lag3` | 0.00309 | 0.0000 |
| 11 | `ma_cross_context__cusum_bars_since_f` | 0.00308 | 0.0174 |
| 12 | `ma_cross_context__adx_28` | 0.00301 | 0.0053 |
| 13 | `ma_geometry__slope_long_r2_20` | 0.00283 | 0.0058 |
| 14 | `ma_geometry__bar_range` | 0.00283 | 0.0200 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag3` | 4.71 ✅ |
| `ma_geometry__dist_lag5` | 4.25 ✅ |
| `ma_cross_context__adx_14` | 2.60 ✅ |
| `ma_cross_context__adx_28` | 2.40 ✅ |
| `ma_cross_context__range_w1` | 1.47 ✅ |
| `ma_cross_context__atr_change_10` | 1.46 ✅ |
| `ma_cross_context__di_plus` | 1.44 ✅ |
| `ma_geometry__bar_range` | 1.43 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.39 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.20 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.19 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.15 ✅ |
| `ma_geometry__efficiency_20` | 1.15 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01056, top_mi=0.0289, max_vif=4.71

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

![joint_ma_cross_context_adx_14](plots/joint_ma_cross_context_adx_14.png)

![joint_ma_cross_context_di_plus](plots/joint_ma_cross_context_di_plus.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)
