# Feature Lab: fn_QTUM_sl14

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 1.5, 'mode': 'margin', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `QTUM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **99**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_rank_200` | 0.02258 | 0.0243 |
| 2 | `ma_cross_context__natr_14` | 0.01357 | 0.0301 |
| 3 | `ma_geometry__slope_short_r2_10` | 0.00766 | 0.0000 |
| 4 | `ma_geometry__dist_acc` | 0.00698 | 0.0060 |
| 5 | `ma_cross_context__dist_high_m1` | 0.00600 | 0.0342 |
| 6 | `ma_cross_context__rvol_ratio_10_50` | 0.00559 | 0.0098 |
| 7 | `ma_cross_context__cusum_net_f` | 0.00555 | 0.0062 |
| 8 | `ma_geometry__upper_wick` | 0.00462 | 0.0000 |
| 9 | `ma_geometry__bar_above_long` | 0.00381 | 0.0034 |
| 10 | `ma_cross_context__cusum_fill_neg_f` | 0.00339 | 0.0270 |
| 11 | `ma_cross_context__di_minus` | 0.00334 | 0.0159 |
| 12 | `ma_cross_context__cusum_align_f_s` | 0.00313 | 0.0217 |
| 13 | `ma_cross_context__bars_since_low_w1` | 0.00312 | 0.0361 |
| 14 | `ma_geometry__slope_short_10` | 0.00274 | 0.0153 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_net_f` | 3.87 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 3.80 ✅ |
| `ma_geometry__bar_above_long` | 2.15 ✅ |
| `ma_cross_context__di_minus` | 1.86 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.74 ✅ |
| `ma_cross_context__natr_14` | 1.40 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.36 ✅ |
| `ma_cross_context__dist_high_m1` | 1.36 ✅ |
| `ma_geometry__dist_acc` | 1.35 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.32 ✅ |
| `ma_geometry__slope_short_10` | 1.30 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.30 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.20 ✅ |
| `ma_geometry__upper_wick` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02258, top_mi=0.0361, max_vif=3.87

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

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_cross_context_natr_14](plots/joint_ma_cross_context_natr_14.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
