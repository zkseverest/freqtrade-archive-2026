# Feature Lab: pp_band_ch_mae8

**Target:** `ma_cross_quality` {'horizon': 8, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_low_w2` | 0.01803 | 0.0095 |
| 2 | `ma_cross_context__cusum_flips_96` | 0.01450 | 0.0018 |
| 3 | `ma_cross_context__atr_change_10` | 0.00846 | 0.0358 |
| 4 | `ma_cross_context__dist_low_m1` | 0.00807 | 0.0213 |
| 5 | `ma_geometry__bar_range` | 0.00673 | 0.0386 |
| 6 | `ma_cross_context__cusum_fill_neg_s` | 0.00602 | 0.0033 |
| 7 | `ma_cross_context__cusum_fill_pos_f` | 0.00593 | 0.0019 |
| 8 | `ma_geometry__dist_lag5` | 0.00536 | 0.0233 |
| 9 | `ma_cross_context__range_m1_over_w1` | 0.00526 | 0.0290 |
| 10 | `ma_cross_context__cusum_rate_96` | 0.00490 | 0.0257 |
| 11 | `ma_cross_context__bars_since_high_w1` | 0.00446 | 0.0005 |
| 12 | `ma_geometry_ext__dist_curv_10` | 0.00384 | 0.0148 |
| 13 | `ma_cross_context__range_w1` | 0.00382 | 0.0149 |
| 14 | `ma_geometry__dist_acc` | 0.00302 | 0.0300 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__dist_curv_10` | 3.54 ✅ |
| `ma_geometry__dist_lag5` | 3.34 ✅ |
| `ma_cross_context__dist_low_w2` | 2.61 ✅ |
| `ma_cross_context__dist_low_m1` | 2.18 ✅ |
| `ma_cross_context__cusum_rate_96` | 2.13 ✅ |
| `ma_cross_context__range_w1` | 2.05 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.89 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.67 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.61 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.60 ✅ |
| `ma_geometry__dist_acc` | 1.58 ✅ |
| `ma_cross_context__atr_change_10` | 1.44 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.19 ✅ |
| `ma_geometry__bar_range` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01803, top_mi=0.0386, max_vif=3.54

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

![joint_ma_cross_context_cusum_flips_96](plots/joint_ma_cross_context_cusum_flips_96.png)

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)
