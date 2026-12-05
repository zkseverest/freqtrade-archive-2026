# Feature Lab: t4_sui_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 8.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `SUI/USDT:USDT` | **TF:** `2h` | **Range:** `20240101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **88**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__bar_range` | 0.03660 | 0.0328 |
| 2 | `ma_cross_context__bb_width_20` | 0.03261 | 0.0622 |
| 3 | `ma_cross_context__vol_rank_200` | 0.01284 | 0.0567 |
| 4 | `ma_cross_context__adx_change_1` | 0.01243 | 0.0121 |
| 5 | `ma_cross_context__atr_change_10` | 0.01009 | 0.0281 |
| 6 | `ma_geometry_ext__atr_vs_dist` | 0.00898 | 0.0230 |
| 7 | `ma_cross_context__rvol_ratio_10_50` | 0.00750 | 0.0000 |
| 8 | `ma_geometry__dist_z_50` | 0.00486 | 0.0135 |
| 9 | `ma_geometry_ext__slope_short_std_20` | 0.00351 | 0.0196 |
| 10 | `ma_cross_context__atr_ratio_7_28` | 0.00331 | 0.1003 |
| 11 | `ma_geometry__approach_gap` | 0.00283 | 0.0000 |
| 12 | `ma_cross_context__parkinson_20` | 0.00271 | 0.0276 |
| 13 | `ma_cross_context__adx_slope_5` | 0.00256 | 0.0060 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 5.38 ⚠️ |
| `ma_cross_context__atr_ratio_7_28` | 4.79 ✅ |
| `ma_cross_context__atr_change_10` | 4.44 ✅ |
| `ma_cross_context__parkinson_20` | 3.99 ✅ |
| `ma_cross_context__adx_change_1` | 2.94 ✅ |
| `ma_cross_context__adx_slope_5` | 2.43 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 2.32 ✅ |
| `ma_cross_context__vol_rank_200` | 2.23 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.93 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.74 ✅ |
| `ma_geometry__approach_gap` | 1.70 ✅ |
| `ma_geometry__bar_range` | 1.62 ✅ |
| `ma_geometry__dist_z_50` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.03660, top_mi=0.1003, max_vif=5.38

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)
