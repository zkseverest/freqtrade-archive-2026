# Feature Lab: t3_xrp_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.5, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 8, 'long': 34, 'kind': 'sma'}
**Pair:** `XRP/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__atr_ratio_7_28` | 0.01628 | 0.0080 |
| 2 | `ma_cross_context__cusum_fill_pos_f` | 0.01002 | 0.0084 |
| 3 | `ma_geometry__lower_wick` | 0.00933 | 0.0222 |
| 4 | `ma_cross_context__gap_low_w1_m1` | 0.00666 | 0.0221 |
| 5 | `ma_geometry__slope_long_r2_20` | 0.00561 | 0.0153 |
| 6 | `ma_geometry__dist_acc` | 0.00441 | 0.0000 |
| 7 | `ma_cross_context__vol_rank_200` | 0.00361 | 0.1484 |
| 8 | `ma_cross_context__adx_28` | 0.00341 | 0.0251 |
| 9 | `ma_geometry__approach_gap` | 0.00303 | 0.0000 |
| 10 | `ma_cross_context__adx_slope_5` | 0.00279 | 0.0090 |
| 11 | `ma_cross_context__pos_in_m1` | 0.00256 | 0.0237 |
| 12 | `ma_geometry__body_to_range` | 0.00247 | 0.0405 |
| 13 | `ma_geometry__dist_lag5` | 0.00245 | 0.0000 |
| 14 | `ma_geometry__dist_std_20` | 0.00235 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__gap_low_w1_m1` | 2.06 ✅ |
| `ma_cross_context__pos_in_m1` | 1.97 ✅ |
| `ma_cross_context__vol_rank_200` | 1.77 ✅ |
| `ma_cross_context__adx_28` | 1.74 ✅ |
| `ma_cross_context__adx_slope_5` | 1.64 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.55 ✅ |
| `ma_geometry__dist_std_20` | 1.50 ✅ |
| `ma_geometry__lower_wick` | 1.28 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.27 ✅ |
| `ma_geometry__dist_acc` | 1.26 ✅ |
| `ma_geometry__dist_lag5` | 1.19 ✅ |
| `ma_geometry__body_to_range` | 1.16 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.10 ✅ |
| `ma_geometry__approach_gap` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01628, top_mi=0.1484, max_vif=2.06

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

![joint_ma_cross_context_atr_ratio_7_28](plots/joint_ma_cross_context_atr_ratio_7_28.png)

![joint_ma_cross_context_cusum_fill_pos_f](plots/joint_ma_cross_context_cusum_fill_pos_f.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
