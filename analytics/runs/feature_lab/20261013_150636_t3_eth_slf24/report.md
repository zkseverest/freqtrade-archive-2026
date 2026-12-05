# Feature Lab: t3_eth_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 12, 'long': 48, 'kind': 'wma'}
**Pair:** `ETH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.02043 | 0.0307 |
| 2 | `ma_cross_context__gap_low_w1_m1` | 0.01754 | 0.0022 |
| 3 | `ma_cross_context__vol_rank_200` | 0.01288 | 0.0560 |
| 4 | `ma_geometry_ext__ribbon_width` | 0.00968 | 0.0034 |
| 5 | `ma_geometry__dist_std_20` | 0.00883 | 0.0000 |
| 6 | `ma_geometry__slope_short_r2_10` | 0.00807 | 0.0000 |
| 7 | `ma_cross_context__bars_since_high_w1` | 0.00780 | 0.0442 |
| 8 | `ma_cross_context__atr_change_10` | 0.00644 | 0.0234 |
| 9 | `ma_cross_context__cusum_fill_neg_f` | 0.00580 | 0.0054 |
| 10 | `ma_geometry__approach_gap` | 0.00407 | 0.0000 |
| 11 | `ma_geometry_ext__curv_short_5` | 0.00350 | 0.0075 |
| 12 | `ma_geometry__lower_wick` | 0.00290 | 0.0000 |
| 13 | `ma_cross_context__range_m1_over_w1` | 0.00259 | 0.0368 |
| 14 | `ma_geometry__slope_long_3` | 0.00214 | 0.0102 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_3` | 2.84 ✅ |
| `ma_geometry_ext__curv_short_5` | 2.78 ✅ |
| `ma_geometry__dist_std_20` | 2.13 ✅ |
| `ma_cross_context__vol_rank_200` | 2.01 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.81 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.74 ✅ |
| `ma_cross_context__parkinson_20` | 1.68 ✅ |
| `ma_cross_context__atr_change_10` | 1.54 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.48 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.42 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.26 ✅ |
| `ma_geometry__lower_wick` | 1.14 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.13 ✅ |
| `ma_geometry__approach_gap` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02043, top_mi=0.0560, max_vif=2.84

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

![joint_ma_cross_context_gap_low_w1_m1](plots/joint_ma_cross_context_gap_low_w1_m1.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
