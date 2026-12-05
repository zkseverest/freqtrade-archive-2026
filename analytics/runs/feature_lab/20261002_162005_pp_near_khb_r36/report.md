# Feature Lab: pp_near_khb_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **86**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__close_pos_in_bar` | 0.02907 | 0.0000 |
| 2 | `ma_cross_context__di_minus` | 0.02068 | 0.0773 |
| 3 | `ma_cross_context__cusum_align_f_s` | 0.01942 | 0.0093 |
| 4 | `ma_geometry__upper_wick` | 0.01052 | 0.0000 |
| 5 | `ma_cross_context__adx_14` | 0.00744 | 0.0024 |
| 6 | `ma_cross_context__adx_slope_5` | 0.00598 | 0.0208 |
| 7 | `ma_geometry__slope_short_r2_10` | 0.00591 | 0.0135 |
| 8 | `ma_cross_context__gap_high_w1_m1` | 0.00545 | 0.0275 |
| 9 | `ma_cross_context__vol_rank_200` | 0.00544 | 0.1374 |
| 10 | `ma_cross_context__bb_width_rank_200` | 0.00440 | 0.0437 |
| 11 | `ma_cross_context__dist_high_m1` | 0.00327 | 0.0750 |
| 12 | `ma_cross_context__parkinson_20` | 0.00258 | 0.1826 |
| 13 | `ma_geometry__bar_range` | 0.00243 | 0.0000 |
| 14 | `ma_cross_context__bars_since_low_w1` | 0.00204 | 0.0136 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__gap_high_w1_m1` | 7.04 ⚠️ |
| `ma_cross_context__dist_high_m1` | 6.94 ⚠️ |
| `ma_cross_context__di_minus` | 3.64 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.91 ✅ |
| `ma_cross_context__vol_rank_200` | 2.34 ✅ |
| `ma_cross_context__adx_14` | 1.95 ✅ |
| `ma_cross_context__parkinson_20` | 1.57 ✅ |
| `ma_geometry__bar_range` | 1.51 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.47 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.45 ✅ |
| `ma_geometry__upper_wick` | 1.38 ✅ |
| `ma_cross_context__adx_slope_5` | 1.38 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.31 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02907, top_mi=0.1826, max_vif=7.04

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

![joint_ma_cross_context_cusum_align_f_s](plots/joint_ma_cross_context_cusum_align_f_s.png)

![joint_ma_cross_context_di_minus](plots/joint_ma_cross_context_di_minus.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)
