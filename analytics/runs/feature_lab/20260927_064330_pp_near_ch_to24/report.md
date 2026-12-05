# Feature Lab: pp_near_ch_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_low_w2` | 0.02637 | 0.0459 |
| 2 | `ma_cross_context__vol_x_adx` | 0.02296 | 0.0280 |
| 3 | `ma_cross_context__bars_since_low_w1` | 0.01070 | 0.0095 |
| 4 | `ma_cross_context__pos_in_w2` | 0.00749 | 0.0217 |
| 5 | `ma_cross_context__range_m1_over_w1` | 0.00485 | 0.0026 |
| 6 | `ma_cross_context__vol_rank_200` | 0.00459 | 0.0301 |
| 7 | `ma_cross_context__adx_28` | 0.00402 | 0.0301 |
| 8 | `ma_geometry_ext__slope_short_std_20` | 0.00394 | 0.0049 |
| 9 | `ma_geometry_ext__ribbon_width` | 0.00311 | 0.0166 |
| 10 | `ma_geometry__dist_lag1` | 0.00283 | 0.0061 |
| 11 | `ma_geometry__n_cross_100` | 0.00281 | 0.0527 |
| 12 | `ma_cross_context__dist_high_w2` | 0.00270 | 0.0129 |
| 13 | `ma_cross_context__rvol_ratio_10_50` | 0.00264 | 0.0120 |
| 14 | `ma_cross_context__cusum_align_f_s` | 0.00253 | 0.0006 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w2` | 6.83 ⚠️ |
| `ma_cross_context__dist_high_w2` | 4.82 ✅ |
| `ma_cross_context__dist_low_w2` | 3.78 ✅ |
| `ma_geometry_ext__ribbon_width` | 3.24 ✅ |
| `ma_cross_context__adx_28` | 3.18 ✅ |
| `ma_cross_context__vol_x_adx` | 2.54 ✅ |
| `ma_cross_context__vol_rank_200` | 2.25 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.73 ✅ |
| `ma_geometry__dist_lag1` | 1.44 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.32 ✅ |
| `ma_geometry__n_cross_100` | 1.32 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.21 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.13 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02637, top_mi=0.0527, max_vif=6.83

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

![joint_ma_cross_context_bars_since_low_w1](plots/joint_ma_cross_context_bars_since_low_w1.png)

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)
