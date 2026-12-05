# Feature Lab: pp_near_fa_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **97**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_high_w1` | 0.01386 | 0.0237 |
| 2 | `ma_geometry_ext__px_above_short_frac_20` | 0.01180 | 0.0062 |
| 3 | `ma_cross_context__atr_change_10` | 0.00805 | 0.0104 |
| 4 | `ma_cross_context__di_minus` | 0.00758 | 0.0085 |
| 5 | `ma_geometry__dist_pct` | 0.00650 | 0.0073 |
| 6 | `ma_geometry_ext__atr_vs_dist` | 0.00636 | 0.0177 |
| 7 | `ma_geometry_ext__dist_reg_r2_10` | 0.00566 | 0.0006 |
| 8 | `ma_cross_context__gap_low_w1_m1` | 0.00553 | 0.0018 |
| 9 | `ma_cross_context__parkinson_20` | 0.00477 | 0.0124 |
| 10 | `ma_cross_context__atr_ratio_7_28` | 0.00468 | 0.0014 |
| 11 | `ma_geometry__dist_lag5` | 0.00464 | 0.0084 |
| 12 | `ma_cross_context__range_w1` | 0.00451 | 0.0154 |
| 13 | `ma_cross_context__cusum_align_f_s` | 0.00441 | 0.0080 |
| 14 | `ma_cross_context__dist_low_w2` | 0.00427 | 0.0247 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_high_w1` | 6.21 ⚠️ |
| `ma_cross_context__range_w1` | 5.03 ⚠️ |
| `ma_cross_context__atr_change_10` | 3.27 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 3.23 ✅ |
| `ma_cross_context__dist_low_w2` | 3.16 ✅ |
| `ma_cross_context__di_minus` | 2.06 ✅ |
| `ma_geometry__dist_lag5` | 1.84 ✅ |
| `ma_geometry__dist_pct` | 1.76 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.62 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.41 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.10 ✅ |
| `ma_cross_context__parkinson_20` | 1.06 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.06 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01386, top_mi=0.0247, max_vif=6.21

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

![joint_ma_cross_context_dist_high_w1](plots/joint_ma_cross_context_dist_high_w1.png)

![joint_ma_geometry_ext_px_above_short_frac_20](plots/joint_ma_geometry_ext_px_above_short_frac_20.png)
