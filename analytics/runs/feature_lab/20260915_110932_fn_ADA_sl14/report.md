# Feature Lab: fn_ADA_sl14

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.5, 'mode': 'margin', 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `ADA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **87**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__dist_lag1` | 0.02557 | 0.0892 |
| 2 | `ma_cross_context__cusum_align_f_s` | 0.02530 | 0.0049 |
| 3 | `ma_geometry__body_to_range` | 0.02472 | 0.0043 |
| 4 | `ma_geometry_ext__bars_to_cross_est` | 0.02385 | 0.0347 |
| 5 | `ma_cross_context__cusum_flips_96` | 0.02090 | 0.0518 |
| 6 | `ma_cross_context__cusum_fill_pos_f` | 0.01686 | 0.0906 |
| 7 | `ma_cross_context__atr_change_10` | 0.01389 | 0.0557 |
| 8 | `ma_cross_context__di_minus` | 0.01269 | 0.0426 |
| 9 | `ma_cross_context__vol_rank_200` | 0.01193 | 0.0468 |
| 10 | `ma_geometry__slope_long_r2_20` | 0.00800 | 0.0109 |
| 11 | `ma_cross_context__cusum_fill_neg_f` | 0.00716 | 0.0607 |
| 12 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00645 | 0.0005 |
| 13 | `ma_geometry__body` | 0.00409 | 0.0762 |
| 14 | `ma_cross_context__cusum_rate_96` | 0.00310 | 0.0477 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag1` | 2.73 ✅ |
| `ma_cross_context__di_minus` | 2.57 ✅ |
| `ma_cross_context__cusum_rate_96` | 2.48 ✅ |
| `ma_cross_context__cusum_flips_96` | 2.29 ✅ |
| `ma_cross_context__vol_rank_200` | 1.81 ✅ |
| `ma_cross_context__atr_change_10` | 1.66 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.55 ✅ |
| `ma_geometry__body` | 1.52 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.45 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.33 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.31 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.17 ✅ |
| `ma_geometry__body_to_range` | 1.14 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02557, top_mi=0.0906, max_vif=2.73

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

![joint_ma_cross_context_cusum_align_f_s](plots/joint_ma_cross_context_cusum_align_f_s.png)

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)

![joint_ma_geometry_dist_lag1](plots/joint_ma_geometry_dist_lag1.png)
