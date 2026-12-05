# Feature Lab: pp_hbar_fa_tp36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.01410 | 0.0062 |
| 2 | `ma_geometry_ext__slope_short_std_20` | 0.01117 | 0.0028 |
| 3 | `ma_cross_context__cusum_fill_pos_s` | 0.00902 | 0.0017 |
| 4 | `ma_geometry_ext__curv_long_10` | 0.00547 | 0.0145 |
| 5 | `ma_cross_context__bb_width_20` | 0.00469 | 0.0004 |
| 6 | `ma_geometry_ext__ribbon_width` | 0.00464 | 0.0194 |
| 7 | `ma_geometry_ext__px_vs_mid` | 0.00379 | 0.0059 |
| 8 | `ma_cross_context__dist_high_w2` | 0.00321 | 0.0156 |
| 9 | `ma_cross_context__adx_slope_5` | 0.00270 | 0.0029 |
| 10 | `ma_cross_context__atr_change_10` | 0.00220 | 0.0018 |
| 11 | `ma_geometry__slope_short_r2_10` | 0.00212 | 0.0123 |
| 12 | `ma_cross_context__cusum_bars_since_s` | 0.00195 | 0.0050 |
| 13 | `ma_geometry__dist_min_20` | 0.00172 | 0.0134 |
| 14 | `ma_geometry__px_vs_long_pct` | 0.00136 | 0.0054 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 6.65 ⚠️ |
| `ma_geometry__px_vs_long_pct` | 4.87 ✅ |
| `ma_cross_context__bb_width_20` | 4.59 ✅ |
| `ma_cross_context__parkinson_20` | 3.62 ✅ |
| `ma_geometry__dist_min_20` | 2.24 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 2.03 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.73 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.68 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.59 ✅ |
| `ma_cross_context__atr_change_10` | 1.56 ✅ |
| `ma_cross_context__dist_high_w2` | 1.53 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.47 ✅ |
| `ma_cross_context__adx_slope_5` | 1.08 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01410, top_mi=0.0194, max_vif=6.65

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

![joint_ma_cross_context_cusum_fill_pos_s](plots/joint_ma_cross_context_cusum_fill_pos_s.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_ext_slope_short_std_20](plots/joint_ma_geometry_ext_slope_short_std_20.png)
