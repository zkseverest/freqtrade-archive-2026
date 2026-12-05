# Feature Lab: pp_iota_ch_tp12

**Target:** `ma_cross_outcome` {'horizon': 12, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 20, 'long': 100, 'kind': 'wma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.02863 | 0.0078 |
| 2 | `ma_cross_context__cusum_net_s` | 0.01527 | 0.0054 |
| 3 | `ma_geometry__slope_short_r2_10` | 0.01456 | 0.0000 |
| 4 | `ma_cross_context__adx_14` | 0.01212 | 0.0083 |
| 5 | `ma_geometry_ext__short_vs_mid` | 0.00738 | 0.0346 |
| 6 | `ma_cross_context__bars_since_high_w1` | 0.00724 | 0.0157 |
| 7 | `ma_geometry__body_to_range` | 0.00695 | 0.0146 |
| 8 | `ma_geometry_ext__xlong_slope_20` | 0.00672 | 0.0040 |
| 9 | `ma_cross_context__atr_ratio_7_28` | 0.00671 | 0.0097 |
| 10 | `ma_cross_context__cusum_bars_since_s` | 0.00647 | 0.0155 |
| 11 | `ma_cross_context__atr_change_10` | 0.00590 | 0.0098 |
| 12 | `ma_geometry__n_cross_100` | 0.00516 | 0.0332 |
| 13 | `ma_cross_context__di_plus` | 0.00446 | 0.0173 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__atr_ratio_7_28` | 3.82 ✅ |
| `ma_cross_context__atr_change_10` | 3.63 ✅ |
| `ma_geometry_ext__short_vs_mid` | 2.09 ✅ |
| `ma_cross_context__di_plus` | 2.03 ✅ |
| `ma_cross_context__cusum_net_s` | 1.46 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 1.31 ✅ |
| `ma_cross_context__adx_14` | 1.31 ✅ |
| `ma_cross_context__parkinson_20` | 1.29 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.27 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.27 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.24 ✅ |
| `ma_geometry__n_cross_100` | 1.14 ✅ |
| `ma_geometry__body_to_range` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.02863, top_mi=0.0346, max_vif=3.82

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

![joint_ma_cross_context_cusum_net_s](plots/joint_ma_cross_context_cusum_net_s.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
