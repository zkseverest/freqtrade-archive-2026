# Feature Lab: t2_doge_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 8.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `DOGE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__vol_x_adx` | 0.03244 | 0.0463 |
| 2 | `ma_cross_context__parkinson_20` | 0.02672 | 0.0472 |
| 3 | `ma_cross_context__bb_width_20` | 0.02334 | 0.0331 |
| 4 | `ma_geometry_ext__bars_to_cross_est` | 0.01744 | 0.0028 |
| 5 | `ma_cross_context__vol_rank_200` | 0.01476 | 0.0173 |
| 6 | `ma_geometry_ext__slope_rank_short_100` | 0.01162 | 0.0077 |
| 7 | `ma_cross_context__adx_fast_slow` | 0.01149 | 0.0009 |
| 8 | `ma_geometry__efficiency_20` | 0.01038 | 0.0313 |
| 9 | `ma_geometry__dist_min_20` | 0.00968 | 0.0000 |
| 10 | `ma_cross_context__bars_since_low_w1` | 0.00764 | 0.0120 |
| 11 | `ma_geometry__upper_wick` | 0.00744 | 0.0000 |
| 12 | `ma_geometry__dist_lag5` | 0.00710 | 0.0140 |
| 13 | `ma_geometry__slope_short_r2_10` | 0.00631 | 0.0086 |
| 14 | `ma_cross_context__atr_ratio_7_28` | 0.00481 | 0.0047 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 6.09 ⚠️ |
| `ma_geometry__dist_lag5` | 5.91 ⚠️ |
| `ma_cross_context__parkinson_20` | 5.85 ⚠️ |
| `ma_geometry_ext__slope_rank_short_100` | 4.49 ✅ |
| `ma_cross_context__vol_rank_200` | 2.87 ✅ |
| `ma_cross_context__vol_x_adx` | 2.53 ✅ |
| `ma_geometry__dist_min_20` | 2.32 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.57 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.51 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.27 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.21 ✅ |
| `ma_geometry__efficiency_20` | 1.13 ✅ |
| `ma_geometry__upper_wick` | 1.10 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03244, top_mi=0.0472, max_vif=6.09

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)
