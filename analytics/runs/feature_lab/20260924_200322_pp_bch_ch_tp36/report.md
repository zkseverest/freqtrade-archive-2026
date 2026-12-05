# Feature Lab: pp_bch_ch_tp36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.5, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.04888 | 0.0156 |
| 2 | `ma_geometry__slope_long_r2_20` | 0.01393 | 0.0341 |
| 3 | `ma_cross_context__range_m1_over_w1` | 0.01157 | 0.0127 |
| 4 | `ma_geometry__dist_lag1` | 0.01055 | 0.0051 |
| 5 | `ma_cross_context__vol_rank_200` | 0.00771 | 0.0215 |
| 6 | `ma_geometry__slope_long_10` | 0.00748 | 0.0191 |
| 7 | `ma_cross_context__dist_low_m1` | 0.00713 | 0.0053 |
| 8 | `ma_cross_context__bb_width_20` | 0.00600 | 0.0158 |
| 9 | `ma_geometry__bar_above_long` | 0.00509 | 0.0051 |
| 10 | `ma_geometry__dist_lag3` | 0.00443 | 0.0067 |
| 11 | `ma_cross_context__cusum_fill_pos_s` | 0.00406 | 0.0069 |
| 12 | `ma_geometry__dist_max_20` | 0.00367 | 0.0004 |
| 13 | `ma_geometry__dist_pct_rank_200` | 0.00366 | 0.0189 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag3` | 6.99 ⚠️ |
| `ma_geometry__slope_long_10` | 4.34 ✅ |
| `ma_cross_context__bb_width_20` | 3.58 ✅ |
| `ma_cross_context__parkinson_20` | 3.58 ✅ |
| `ma_geometry__bar_above_long` | 3.03 ✅ |
| `ma_geometry__dist_lag1` | 2.83 ✅ |
| `ma_geometry__dist_max_20` | 2.22 ✅ |
| `ma_cross_context__vol_rank_200` | 1.87 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.53 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.38 ✅ |
| `ma_cross_context__dist_low_m1` | 1.32 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.23 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.04888, top_mi=0.0341, max_vif=6.99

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_range_m1_over_w1](plots/joint_ma_cross_context_range_m1_over_w1.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
