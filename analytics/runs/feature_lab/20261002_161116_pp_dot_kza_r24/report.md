# Feature Lab: pp_dot_kza_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__dist_low_w1` | 0.01043 | 0.0192 |
| 2 | `ma_geometry_ext__ribbon_width` | 0.00786 | 0.0269 |
| 3 | `ma_cross_context__adx_slope_5` | 0.00519 | 0.0239 |
| 4 | `ma_geometry__n_cross_50` | 0.00489 | 0.0270 |
| 5 | `ma_cross_context__adx_fast_slow` | 0.00487 | 0.0159 |
| 6 | `ma_cross_context__atr_ratio_7_28` | 0.00424 | 0.0001 |
| 7 | `ma_cross_context__bb_width_20` | 0.00415 | 0.2136 |
| 8 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00390 | 0.0057 |
| 9 | `ma_cross_context__gap_high_w1_m1` | 0.00274 | 0.0153 |
| 10 | `ma_cross_context__cusum_align_f_s` | 0.00247 | 0.0004 |
| 11 | `ma_cross_context__bars_since_high_w1` | 0.00239 | 0.0194 |
| 12 | `ma_cross_context__pos_in_m1` | 0.00202 | 0.0026 |
| 13 | `ma_cross_context__adx_28` | 0.00157 | 0.0192 |
| 14 | `ma_geometry__dist_z_50` | 0.00142 | 0.0639 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_m1` | 3.18 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 2.86 ✅ |
| `ma_cross_context__adx_28` | 2.83 ✅ |
| `ma_geometry__dist_z_50` | 2.16 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.02 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.81 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.70 ✅ |
| `ma_cross_context__adx_slope_5` | 1.61 ✅ |
| `ma_cross_context__dist_low_w1` | 1.42 ✅ |
| `ma_geometry__n_cross_50` | 1.29 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.28 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.21 ✅ |
| `ma_cross_context__bb_width_20` | 1.15 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01043, top_mi=0.2136, max_vif=3.18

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

![joint_ma_cross_context_adx_slope_5](plots/joint_ma_cross_context_adx_slope_5.png)

![joint_ma_cross_context_dist_low_w1](plots/joint_ma_cross_context_dist_low_w1.png)

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)
