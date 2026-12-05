# Feature Lab: t3_link_mae18_w24

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'sma'}
**Pair:** `LINK/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__slope_long_20` | 0.01291 | 0.0146 |
| 2 | `ma_cross_context__atr_change_10` | 0.01182 | 0.0325 |
| 3 | `ma_cross_context__dist_low_m1` | 0.01174 | 0.0335 |
| 4 | `ma_geometry__slope_long_r2_20` | 0.01133 | 0.0120 |
| 5 | `ma_cross_context__adx_slope_5` | 0.01126 | 0.0260 |
| 6 | `ma_cross_context__pos_in_w2` | 0.00888 | 0.0108 |
| 7 | `ma_cross_context__bars_since_high_w1` | 0.00864 | 0.0321 |
| 8 | `ma_geometry_ext__xlong_slope_20` | 0.00728 | 0.0108 |
| 9 | `ma_geometry_ext__slope_short_std_20` | 0.00676 | 0.0633 |
| 10 | `ma_geometry__lower_wick` | 0.00675 | 0.0459 |
| 11 | `ma_geometry__upper_wick` | 0.00604 | 0.0133 |
| 12 | `ma_cross_context__gap_high_w1_m1` | 0.00598 | 0.0763 |
| 13 | `ma_geometry__prev_state_len` | 0.00566 | 0.0363 |
| 14 | `ma_cross_context__cusum_fill_neg_s` | 0.00549 | 0.0253 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__xlong_slope_20` | 3.28 ✅ |
| `ma_geometry__slope_long_20` | 2.58 ✅ |
| `ma_cross_context__pos_in_w2` | 2.27 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.94 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.71 ✅ |
| `ma_cross_context__dist_low_m1` | 1.70 ✅ |
| `ma_cross_context__atr_change_10` | 1.38 ✅ |
| `ma_cross_context__adx_slope_5` | 1.32 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.27 ✅ |
| `ma_geometry__prev_state_len` | 1.26 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.21 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.19 ✅ |
| `ma_geometry__lower_wick` | 1.16 ✅ |
| `ma_geometry__upper_wick` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01291, top_mi=0.0763, max_vif=3.28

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

![joint_ma_cross_context_dist_low_m1](plots/joint_ma_cross_context_dist_low_m1.png)

![joint_ma_geometry_slope_long_20](plots/joint_ma_geometry_slope_long_20.png)
