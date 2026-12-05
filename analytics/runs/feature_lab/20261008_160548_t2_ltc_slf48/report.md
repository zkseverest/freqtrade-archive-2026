# Feature Lab: t2_ltc_slf48

**Target:** `ma_cross_stop_survival` {'horizon': 48, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `LTC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__lower_wick` | 0.01217 | 0.0214 |
| 2 | `ma_cross_context__dist_low_m1` | 0.00981 | 0.0016 |
| 3 | `ma_geometry__dist_z_50` | 0.00756 | 0.0279 |
| 4 | `ma_geometry__n_cross_50` | 0.00695 | 0.0198 |
| 5 | `ma_geometry_ext__slope_rank_short_100` | 0.00580 | 0.0000 |
| 6 | `ma_cross_context__atr_ratio_7_28` | 0.00562 | 0.0053 |
| 7 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00425 | 0.0118 |
| 8 | `ma_geometry_ext__px_above_short_frac_20` | 0.00382 | 0.0185 |
| 9 | `ma_geometry__slope_long_3` | 0.00336 | 0.0000 |
| 10 | `ma_geometry_ext__xlong_slope_20` | 0.00293 | 0.0275 |
| 11 | `ma_geometry__upper_wick` | 0.00270 | 0.0011 |
| 12 | `ma_geometry__n_cross_100` | 0.00209 | 0.0000 |
| 13 | `ma_geometry__slope_short_streak` | 0.00191 | 0.0000 |
| 14 | `ma_cross_context__cusum_fill_pos_s` | 0.00148 | 0.0137 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__slope_rank_short_100` | 5.83 ⚠️ |
| `ma_geometry_ext__xlong_slope_20` | 4.24 ✅ |
| `ma_geometry__dist_z_50` | 3.59 ✅ |
| `ma_geometry__slope_long_3` | 3.46 ✅ |
| `ma_geometry__slope_short_streak` | 2.67 ✅ |
| `ma_geometry__n_cross_50` | 1.74 ✅ |
| `ma_geometry__n_cross_100` | 1.70 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.53 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.49 ✅ |
| `ma_cross_context__dist_low_m1` | 1.27 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.19 ✅ |
| `ma_geometry__lower_wick` | 1.13 ✅ |
| `ma_geometry__upper_wick` | 1.09 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01217, top_mi=0.0279, max_vif=5.83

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

![joint_ma_cross_context_dist_low_m1](plots/joint_ma_cross_context_dist_low_m1.png)

![joint_ma_geometry_dist_z_50](plots/joint_ma_geometry_dist_z_50.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
