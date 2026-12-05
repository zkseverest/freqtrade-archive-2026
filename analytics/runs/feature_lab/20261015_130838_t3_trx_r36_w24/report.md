# Feature Lab: t3_trx_r36_w24

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `TRX/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **97**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry_ext__bars_to_cross_est` | 0.00890 | 0.0084 |
| 2 | `ma_geometry_ext__px_vs_mid` | 0.00844 | 0.0169 |
| 3 | `ma_geometry__slope_short_10` | 0.00778 | 0.0284 |
| 4 | `ma_geometry__approach_gap` | 0.00712 | 0.0606 |
| 5 | `ma_geometry__lower_wick` | 0.00536 | 0.0156 |
| 6 | `ma_cross_context__cusum_rate_96` | 0.00512 | 0.0428 |
| 7 | `ma_geometry_ext__xlong_slope_20` | 0.00452 | 0.0509 |
| 8 | `ma_cross_context__range_w1` | 0.00407 | 0.0237 |
| 9 | `ma_cross_context__vol_rank_200` | 0.00348 | 0.1679 |
| 10 | `ma_geometry_ext__dist_curv_10` | 0.00331 | 0.0209 |
| 11 | `ma_geometry_ext__dist_reg_r2_10` | 0.00288 | 0.0200 |
| 12 | `ma_cross_context__dist_low_m1` | 0.00270 | 0.1092 |
| 13 | `ma_cross_context__rvol_ratio_10_50` | 0.00253 | 0.0527 |
| 14 | `ma_cross_context__adx_28` | 0.00241 | 0.0574 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__dist_curv_10` | 3.56 ✅ |
| `ma_geometry_ext__px_vs_mid` | 3.52 ✅ |
| `ma_geometry__approach_gap` | 1.97 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.91 ✅ |
| `ma_cross_context__range_w1` | 1.79 ✅ |
| `ma_cross_context__dist_low_m1` | 1.74 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.72 ✅ |
| `ma_cross_context__vol_rank_200` | 1.71 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 1.65 ✅ |
| `ma_geometry__slope_short_10` | 1.45 ✅ |
| `ma_cross_context__adx_28` | 1.36 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.28 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.08 ✅ |
| `ma_geometry__lower_wick` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00890, top_mi=0.1679, max_vif=3.56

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

![joint_ma_geometry_ext_bars_to_cross_est](plots/joint_ma_geometry_ext_bars_to_cross_est.png)

![joint_ma_geometry_ext_px_vs_mid](plots/joint_ma_geometry_ext_px_vs_mid.png)

![joint_ma_geometry_slope_short_10](plots/joint_ma_geometry_slope_short_10.png)
