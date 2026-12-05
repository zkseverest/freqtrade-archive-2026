# Feature Lab: pp_near_fa_mrg24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 1.5, 'mode': 'margin', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.01017 | 0.0006 |
| 2 | `ma_cross_context__bars_since_high_w1` | 0.00888 | 0.0206 |
| 3 | `ma_cross_context__pos_in_m1` | 0.00714 | 0.0067 |
| 4 | `ma_cross_context__parkinson_20` | 0.00573 | 0.0302 |
| 5 | `ma_cross_context__dist_low_w1` | 0.00559 | 0.0016 |
| 6 | `ma_cross_context__dist_high_w2` | 0.00529 | 0.0201 |
| 7 | `ma_geometry__lower_wick` | 0.00472 | 0.0322 |
| 8 | `ma_cross_context__dist_low_w2` | 0.00377 | 0.0203 |
| 9 | `ma_cross_context__cusum_fill_neg_s` | 0.00374 | 0.0109 |
| 10 | `ma_cross_context__gap_low_w1_m1` | 0.00358 | 0.0153 |
| 11 | `ma_cross_context__range_w1` | 0.00217 | 0.0071 |
| 12 | `ma_geometry__dist_pct` | 0.00189 | 0.0000 |
| 13 | `ma_cross_context__range_m1_over_w1` | 0.00159 | 0.0533 |
| 14 | `ma_geometry__dist_lag3` | 0.00143 | 0.0134 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_m1` | 8.68 ⚠️ |
| `ma_cross_context__gap_low_w1_m1` | 5.63 ⚠️ |
| `ma_cross_context__dist_low_w1` | 5.28 ⚠️ |
| `ma_cross_context__range_w1` | 4.40 ✅ |
| `ma_cross_context__range_m1_over_w1` | 3.98 ✅ |
| `ma_cross_context__dist_low_w2` | 3.23 ✅ |
| `ma_cross_context__dist_high_w2` | 3.14 ✅ |
| `ma_cross_context__bars_since_high_w1` | 2.05 ✅ |
| `ma_geometry__dist_pct` | 1.99 ✅ |
| `ma_cross_context__vol_rank_200` | 1.91 ✅ |
| `ma_geometry__dist_lag3` | 1.87 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.63 ✅ |
| `ma_cross_context__parkinson_20` | 1.47 ✅ |
| `ma_geometry__lower_wick` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01017, top_mi=0.0533, max_vif=8.68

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

![joint_ma_cross_context_bars_since_high_w1](plots/joint_ma_cross_context_bars_since_high_w1.png)

![joint_ma_cross_context_pos_in_m1](plots/joint_ma_cross_context_pos_in_m1.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
