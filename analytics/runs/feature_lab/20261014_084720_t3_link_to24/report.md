# Feature Lab: t3_link_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 3.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 10, 'long': 40, 'kind': 'sma'}
**Pair:** `LINK/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.01676 | 0.0216 |
| 2 | `ma_cross_context__bb_width_20` | 0.01098 | 0.0261 |
| 3 | `ma_geometry__approach_gap` | 0.00945 | 0.0078 |
| 4 | `ma_cross_context__adx_fast_slow` | 0.00933 | 0.0035 |
| 5 | `ma_cross_context__rvol_ratio_10_50` | 0.00717 | 0.0368 |
| 6 | `ma_cross_context__cusum_rate_96` | 0.00707 | 0.0095 |
| 7 | `ma_cross_context__dist_low_m1` | 0.00586 | 0.0265 |
| 8 | `ma_cross_context__di_minus` | 0.00478 | 0.0070 |
| 9 | `ma_geometry__bar_range` | 0.00339 | 0.0000 |
| 10 | `ma_geometry_ext__atr_vs_dist` | 0.00321 | 0.0112 |
| 11 | `ma_cross_context__vol_rank_200` | 0.00258 | 0.0211 |
| 12 | `ma_cross_context__atr_ratio_7_28` | 0.00257 | 0.0229 |
| 13 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00253 | 0.0490 |
| 14 | `ma_geometry__slope_long_20` | 0.00244 | 0.0240 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 4.94 ✅ |
| `ma_cross_context__parkinson_20` | 4.87 ✅ |
| `ma_cross_context__vol_rank_200` | 2.30 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 2.20 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.12 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.67 ✅ |
| `ma_geometry__approach_gap` | 1.49 ✅ |
| `ma_cross_context__dist_low_m1` | 1.45 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.43 ✅ |
| `ma_geometry__bar_range` | 1.40 ✅ |
| `ma_cross_context__di_minus` | 1.39 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.31 ✅ |
| `ma_geometry__slope_long_20` | 1.28 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.22 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01676, top_mi=0.0490, max_vif=4.94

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

![joint_ma_geometry_approach_gap](plots/joint_ma_geometry_approach_gap.png)
