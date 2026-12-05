# Feature Lab: t3_xmr_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `XMR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **95**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__atr_change_10` | 0.01249 | 0.0215 |
| 2 | `ma_geometry__dist_acc` | 0.00649 | 0.0259 |
| 3 | `ma_cross_context__atr_ratio_7_28` | 0.00596 | 0.0147 |
| 4 | `ma_geometry_ext__px_above_short_frac_20` | 0.00522 | 0.0312 |
| 5 | `ma_cross_context__adx_slope_5` | 0.00428 | 0.0221 |
| 6 | `ma_cross_context__dist_high_w1` | 0.00417 | 0.0025 |
| 7 | `ma_geometry__dist_lag5` | 0.00377 | 0.0126 |
| 8 | `ma_cross_context__vol_x_adx` | 0.00313 | 0.0183 |
| 9 | `ma_cross_context__gap_low_w1_m1` | 0.00299 | 0.0402 |
| 10 | `ma_cross_context__dist_high_m1` | 0.00239 | 0.0258 |
| 11 | `ma_geometry_ext__px_above_long_frac_50` | 0.00208 | 0.0214 |
| 12 | `ma_geometry_ext__px_vs_xlong` | 0.00196 | 0.0000 |
| 13 | `ma_geometry__upper_wick` | 0.00164 | 0.0031 |
| 14 | `ma_cross_context__bars_since_low_w1` | 0.00129 | 0.0192 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 3.81 ✅ |
| `ma_cross_context__atr_change_10` | 3.40 ✅ |
| `ma_cross_context__dist_high_w1` | 3.29 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 3.19 ✅ |
| `ma_geometry_ext__px_above_long_frac_50` | 2.29 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.84 ✅ |
| `ma_cross_context__vol_x_adx` | 1.58 ✅ |
| `ma_geometry__dist_acc` | 1.56 ✅ |
| `ma_geometry__dist_lag5` | 1.53 ✅ |
| `ma_cross_context__dist_high_m1` | 1.48 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.40 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.36 ✅ |
| `ma_cross_context__adx_slope_5` | 1.24 ✅ |
| `ma_geometry__upper_wick` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01249, top_mi=0.0402, max_vif=3.81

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

![joint_ma_cross_context_atr_change_10](plots/joint_ma_cross_context_atr_change_10.png)

![joint_ma_cross_context_atr_ratio_7_28](plots/joint_ma_cross_context_atr_ratio_7_28.png)

![joint_ma_geometry_dist_acc](plots/joint_ma_geometry_dist_acc.png)
