# Feature Lab: pp_hbar_ch_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **126**
- After correlation prune: **86**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__approach_gap` | 0.01528 | 0.0000 |
| 2 | `ma_cross_context__adx_fast_slow` | 0.00925 | 0.0615 |
| 3 | `ma_geometry__dist_max_20` | 0.00767 | 0.0077 |
| 4 | `ma_geometry__body` | 0.00716 | 0.0000 |
| 5 | `ma_geometry__slope_long_20` | 0.00679 | 0.0526 |
| 6 | `ma_cross_context__adx_rank_200` | 0.00616 | 0.0003 |
| 7 | `ma_geometry__slope_long_10` | 0.00575 | 0.0000 |
| 8 | `ma_cross_context__vol_x_adx` | 0.00430 | 0.0127 |
| 9 | `ma_geometry_ext__xlong_slope_20` | 0.00407 | 0.0000 |
| 10 | `ma_cross_context__atr_ratio_7_28` | 0.00357 | 0.0693 |
| 11 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00326 | 0.0367 |
| 12 | `ma_cross_context__adx_change_1` | 0.00294 | 0.0000 |
| 13 | `ma_cross_context__gap_high_w1_m1` | 0.00198 | 0.0296 |
| 14 | `ma_cross_context__pos_in_m1` | 0.00192 | 0.0703 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_10` | 6.60 ⚠️ |
| `ma_geometry__dist_max_20` | 5.18 ⚠️ |
| `ma_cross_context__adx_rank_200` | 3.73 ✅ |
| `ma_cross_context__vol_x_adx` | 3.00 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 2.22 ✅ |
| `ma_geometry__slope_long_20` | 1.93 ✅ |
| `ma_cross_context__pos_in_m1` | 1.93 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 1.93 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.75 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.67 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.59 ✅ |
| `ma_cross_context__adx_change_1` | 1.58 ✅ |
| `ma_geometry__body` | 1.39 ✅ |
| `ma_geometry__approach_gap` | 1.26 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01528, top_mi=0.0703, max_vif=6.60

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

![joint_ma_cross_context_adx_fast_slow](plots/joint_ma_cross_context_adx_fast_slow.png)

![joint_ma_geometry_approach_gap](plots/joint_ma_geometry_approach_gap.png)

![joint_ma_geometry_dist_max_20](plots/joint_ma_geometry_dist_max_20.png)
