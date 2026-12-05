# Feature Lab: t3_bnb_slf36_w24

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `BNB/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **89**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__atr_change_10` | 0.01852 | 0.0250 |
| 2 | `ma_geometry__body` | 0.01227 | 0.0056 |
| 3 | `ma_cross_context__cusum_align_f_s` | 0.01073 | 0.0295 |
| 4 | `ma_cross_context__vol_rank_200` | 0.00902 | 0.0239 |
| 5 | `ma_cross_context__di_ratio` | 0.00880 | 0.0089 |
| 6 | `ma_geometry__lower_wick` | 0.00575 | 0.0000 |
| 7 | `ma_geometry__dist_lag5` | 0.00523 | 0.0000 |
| 8 | `ma_geometry__dist_pct_rank_200` | 0.00385 | 0.0000 |
| 9 | `ma_geometry__dist_lag1` | 0.00375 | 0.0000 |
| 10 | `ma_cross_context__range_m1_over_w1` | 0.00368 | 0.0335 |
| 11 | `ma_geometry__slope_long_r2_20` | 0.00361 | 0.0000 |
| 12 | `ma_geometry__slope_agree` | 0.00332 | 0.0223 |
| 13 | `ma_cross_context__bb_width_rank_200` | 0.00314 | 0.0380 |
| 14 | `ma_cross_context__bars_since_high_w1` | 0.00271 | 0.0358 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag1` | 3.98 ✅ |
| `ma_geometry__dist_lag5` | 3.48 ✅ |
| `ma_cross_context__di_ratio` | 3.26 ✅ |
| `ma_geometry__body` | 3.13 ✅ |
| `ma_cross_context__bb_width_rank_200` | 3.05 ✅ |
| `ma_cross_context__vol_rank_200` | 3.03 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.60 ✅ |
| `ma_cross_context__atr_change_10` | 1.47 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.33 ✅ |
| `ma_geometry__lower_wick` | 1.31 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.20 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.15 ✅ |
| `ma_geometry__slope_agree` | 1.14 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01852, top_mi=0.0380, max_vif=3.98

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

![joint_ma_cross_context_cusum_align_f_s](plots/joint_ma_cross_context_cusum_align_f_s.png)

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)
