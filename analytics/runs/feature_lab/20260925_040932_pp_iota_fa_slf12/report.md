# Feature Lab: pp_iota_fa_slf12

**Target:** `ma_cross_stop_survival` {'horizon': 12, 'sl_mult': 1.5, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__efficiency_20` | 0.01056 | 0.0073 |
| 2 | `ma_geometry__upper_wick` | 0.00983 | 0.0000 |
| 3 | `ma_cross_context__gap_low_w1_m1` | 0.00936 | 0.0367 |
| 4 | `ma_cross_context__dist_low_w1` | 0.00806 | 0.0042 |
| 5 | `ma_cross_context__range_w1` | 0.00684 | 0.0205 |
| 6 | `ma_geometry_ext__dist_curv_10` | 0.00475 | 0.0001 |
| 7 | `ma_cross_context__rvol_ratio_10_50` | 0.00467 | 0.0282 |
| 8 | `ma_geometry__body_to_range` | 0.00368 | 0.0248 |
| 9 | `ma_cross_context__vol_rank_200` | 0.00319 | 0.0187 |
| 10 | `ma_cross_context__atr_change_10` | 0.00291 | 0.0104 |
| 11 | `ma_geometry__slope_short_10` | 0.00222 | 0.0185 |
| 12 | `ma_geometry__dist_lag5` | 0.00204 | 0.0000 |
| 13 | `ma_cross_context__cusum_fill_pos_f` | 0.00201 | 0.0033 |
| 14 | `ma_cross_context__dist_high_w2` | 0.00193 | 0.0101 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__dist_curv_10` | 4.13 ✅ |
| `ma_cross_context__range_w1` | 3.42 ✅ |
| `ma_cross_context__dist_low_w1` | 3.23 ✅ |
| `ma_geometry__dist_lag5` | 3.22 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.24 ✅ |
| `ma_cross_context__dist_high_w2` | 2.07 ✅ |
| `ma_cross_context__atr_change_10` | 2.05 ✅ |
| `ma_geometry__slope_short_10` | 1.45 ✅ |
| `ma_cross_context__vol_rank_200` | 1.43 ✅ |
| `ma_geometry__body_to_range` | 1.27 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.22 ✅ |
| `ma_geometry__upper_wick` | 1.22 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.11 ✅ |
| `ma_geometry__efficiency_20` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01056, top_mi=0.0367, max_vif=4.13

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

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
