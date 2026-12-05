# Feature Lab: pp_band_fa_slf12

**Target:** `ma_cross_stop_survival` {'horizon': 12, 'sl_mult': 1.5, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_cross_context__dist_low_w2` | 0.01974 | 0.0239 |
| 2 | `ma_geometry__dist_z_50` | 0.00714 | 0.0111 |
| 3 | `ma_geometry__body_to_range` | 0.00498 | 0.0098 |
| 4 | `ma_cross_context__parkinson_20` | 0.00464 | 0.0464 |
| 5 | `ma_geometry__bar_range` | 0.00297 | 0.0000 |
| 6 | `ma_cross_context__cusum_bars_since_s` | 0.00277 | 0.0297 |
| 7 | `ma_geometry_ext__mid_vs_long` | 0.00264 | 0.0000 |
| 8 | `ma_cross_context__dist_low_m1` | 0.00251 | 0.0184 |
| 9 | `ma_geometry_ext__px_above_long_frac_50` | 0.00219 | 0.0076 |
| 10 | `ma_geometry_ext__dist_reg_r2_10` | 0.00180 | 0.0020 |
| 11 | `ma_geometry_ext__curv_long_10` | 0.00174 | 0.0169 |
| 12 | `ma_geometry__body` | 0.00141 | 0.0025 |
| 13 | `ma_geometry__slope_long_20` | 0.00141 | 0.0000 |
| 14 | `ma_geometry_ext__px_vs_mid` | 0.00117 | 0.0035 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_z_50` | 8.50 ⚠️ |
| `ma_geometry_ext__px_above_long_frac_50` | 7.56 ⚠️ |
| `ma_geometry_ext__px_vs_mid` | 5.91 ⚠️ |
| `ma_geometry__body` | 2.93 ✅ |
| `ma_cross_context__dist_low_w2` | 2.68 ✅ |
| `ma_geometry_ext__mid_vs_long` | 2.52 ✅ |
| `ma_geometry__slope_long_20` | 2.20 ✅ |
| `ma_cross_context__dist_low_m1` | 2.15 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.94 ✅ |
| `ma_geometry__bar_range` | 1.21 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.19 ✅ |
| `ma_geometry__body_to_range` | 1.14 ✅ |
| `ma_cross_context__parkinson_20` | 1.08 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01974, top_mi=0.0464, max_vif=8.50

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

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)

![joint_ma_geometry_dist_z_50](plots/joint_ma_geometry_dist_z_50.png)
