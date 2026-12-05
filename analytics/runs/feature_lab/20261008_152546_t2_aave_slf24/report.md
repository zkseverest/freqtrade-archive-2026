# Feature Lab: t2_aave_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `AAVE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **92**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__di_plus` | 0.00903 | 0.0362 |
| 2 | `ma_geometry__lower_wick` | 0.00766 | 0.0053 |
| 3 | `ma_cross_context__dist_low_w2` | 0.00651 | 0.0131 |
| 4 | `ma_cross_context__cusum_net_s` | 0.00569 | 0.0113 |
| 5 | `ma_geometry__approach_gap` | 0.00550 | 0.0312 |
| 6 | `ma_geometry__dist_std_20` | 0.00292 | 0.0137 |
| 7 | `ma_geometry__slope_short_streak` | 0.00232 | 0.0035 |
| 8 | `ma_geometry__slope_long_5` | 0.00231 | 0.0127 |
| 9 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00201 | 0.0275 |
| 10 | `ma_cross_context__gap_low_w1_m1` | 0.00191 | 0.0021 |
| 11 | `ma_geometry__upper_wick` | 0.00173 | 0.0024 |
| 12 | `ma_cross_context__bb_width_rank_200` | 0.00125 | 0.0106 |
| 13 | `ma_cross_context__cusum_last_sign_s` | 0.00109 | 0.0056 |
| 14 | `ma_cross_context__vol_rank_200` | 0.00086 | 0.0060 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_rank_200` | 3.13 ✅ |
| `ma_cross_context__vol_rank_200` | 2.51 ✅ |
| `ma_cross_context__cusum_net_s` | 2.20 ✅ |
| `ma_cross_context__di_plus` | 2.18 ✅ |
| `ma_cross_context__dist_low_w2` | 1.83 ✅ |
| `ma_geometry__slope_short_streak` | 1.71 ✅ |
| `ma_cross_context__cusum_last_sign_s` | 1.67 ✅ |
| `ma_geometry__slope_long_5` | 1.55 ✅ |
| `ma_geometry__dist_std_20` | 1.47 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.34 ✅ |
| `ma_geometry__upper_wick` | 1.17 ✅ |
| `ma_geometry__approach_gap` | 1.17 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.14 ✅ |
| `ma_geometry__lower_wick` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00903, top_mi=0.0362, max_vif=3.13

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

![joint_ma_cross_context_di_plus](plots/joint_ma_cross_context_di_plus.png)

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
