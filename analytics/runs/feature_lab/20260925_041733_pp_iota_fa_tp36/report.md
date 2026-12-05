# Feature Lab: pp_iota_fa_tp36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_cross_context__cusum_rate_96` | 0.01500 | 0.0439 |
| 2 | `ma_geometry__lower_wick` | 0.01200 | 0.0069 |
| 3 | `ma_cross_context__gap_low_w1_m1` | 0.01143 | 0.0382 |
| 4 | `ma_geometry__body_to_range` | 0.00699 | 0.0124 |
| 5 | `ma_geometry__dist_min_20` | 0.00536 | 0.0032 |
| 6 | `ma_cross_context__rvol_ratio_10_50` | 0.00487 | 0.0187 |
| 7 | `ma_geometry__slope_long_20` | 0.00336 | 0.0230 |
| 8 | `ma_geometry__dist_pct_rank_200` | 0.00319 | 0.0065 |
| 9 | `ma_geometry_ext__dist_curv_10` | 0.00311 | 0.0182 |
| 10 | `ma_geometry__close_pos_in_bar` | 0.00272 | 0.0076 |
| 11 | `ma_cross_context__cusum_fill_pos_f` | 0.00227 | 0.0052 |
| 12 | `ma_geometry__dist_z_50` | 0.00226 | 0.0048 |
| 13 | `ma_cross_context__pos_in_w1` | 0.00213 | 0.0107 |
| 14 | `ma_cross_context__dist_low_w1` | 0.00176 | 0.0110 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_20` | 7.79 ⚠️ |
| `ma_geometry__dist_min_20` | 5.45 ⚠️ |
| `ma_cross_context__pos_in_w1` | 3.99 ✅ |
| `ma_cross_context__dist_low_w1` | 2.80 ✅ |
| `ma_geometry__dist_z_50` | 2.25 ✅ |
| `ma_geometry_ext__dist_curv_10` | 1.75 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.59 ✅ |
| `ma_geometry__lower_wick` | 1.44 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.42 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.31 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.30 ✅ |
| `ma_geometry__body_to_range` | 1.24 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.11 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01500, top_mi=0.0439, max_vif=7.79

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

![joint_ma_cross_context_cusum_rate_96](plots/joint_ma_cross_context_cusum_rate_96.png)

![joint_ma_cross_context_gap_low_w1_m1](plots/joint_ma_cross_context_gap_low_w1_m1.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
