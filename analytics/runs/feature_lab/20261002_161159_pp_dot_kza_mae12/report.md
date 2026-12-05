# Feature Lab: pp_dot_kza_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'ema'}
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
| 1 | `ma_cross_context__atr_ratio_7_28` | 0.01743 | 0.0208 |
| 2 | `ma_cross_context__adx_change_1` | 0.01716 | 0.0313 |
| 3 | `ma_geometry__slope_short_r2_10` | 0.01153 | 0.0296 |
| 4 | `ma_geometry_ext__px_vs_xlong` | 0.01140 | 0.0289 |
| 5 | `ma_cross_context__adx_slope_5` | 0.01008 | 0.0037 |
| 6 | `ma_cross_context__di_minus` | 0.00897 | 0.0248 |
| 7 | `ma_cross_context__atr_change_10` | 0.00887 | 0.0129 |
| 8 | `ma_cross_context__parkinson_20` | 0.00765 | 0.0090 |
| 9 | `ma_cross_context__cusum_align_f_s` | 0.00616 | 0.0309 |
| 10 | `ma_geometry__dist_z_50` | 0.00539 | 0.0442 |
| 11 | `ma_cross_context__adx_rank_200` | 0.00473 | 0.0235 |
| 12 | `ma_cross_context__di_ratio` | 0.00367 | 0.0187 |
| 13 | `ma_geometry__bar_range` | 0.00336 | 0.0222 |
| 14 | `ma_geometry_ext__curv_long_10` | 0.00330 | 0.0285 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__di_ratio` | 4.81 ✅ |
| `ma_cross_context__di_minus` | 3.85 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 3.78 ✅ |
| `ma_cross_context__atr_change_10` | 3.32 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 2.75 ✅ |
| `ma_cross_context__adx_change_1` | 2.10 ✅ |
| `ma_geometry__bar_range` | 1.76 ✅ |
| `ma_cross_context__adx_slope_5` | 1.72 ✅ |
| `ma_cross_context__adx_rank_200` | 1.72 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.63 ✅ |
| `ma_geometry__dist_z_50` | 1.54 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.22 ✅ |
| `ma_cross_context__parkinson_20` | 1.09 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01743, top_mi=0.0442, max_vif=4.81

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

![joint_ma_cross_context_adx_change_1](plots/joint_ma_cross_context_adx_change_1.png)

![joint_ma_cross_context_atr_ratio_7_28](plots/joint_ma_cross_context_atr_ratio_7_28.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
