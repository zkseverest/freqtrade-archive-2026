# Feature Lab: t3_trx_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `TRX/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__vol_rank_200` | 0.01621 | 0.0453 |
| 2 | `ma_cross_context__cusum_align_f_s` | 0.00602 | 0.0098 |
| 3 | `ma_cross_context__cusum_fill_pos_s` | 0.00567 | 0.0018 |
| 4 | `ma_cross_context__range_w1` | 0.00563 | 0.0000 |
| 5 | `ma_cross_context__di_plus` | 0.00479 | 0.0106 |
| 6 | `ma_cross_context__atr_ratio_7_28` | 0.00429 | 0.0168 |
| 7 | `ma_geometry__body_to_range` | 0.00427 | 0.0324 |
| 8 | `ma_cross_context__adx_fast_slow` | 0.00381 | 0.0086 |
| 9 | `ma_cross_context__bb_width_rank_200` | 0.00374 | 0.0639 |
| 10 | `ma_geometry__dist_std_20` | 0.00333 | 0.0349 |
| 11 | `ma_geometry__dist_pct_rank_200` | 0.00277 | 0.0068 |
| 12 | `ma_cross_context__bars_since_high_w1` | 0.00259 | 0.0157 |
| 13 | `ma_cross_context__gap_low_w1_m1` | 0.00180 | 0.0234 |
| 14 | `ma_cross_context__adx_14` | 0.00180 | 0.0081 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_rank_200` | 3.10 ✅ |
| `ma_cross_context__vol_rank_200` | 2.73 ✅ |
| `ma_cross_context__range_w1` | 1.86 ✅ |
| `ma_geometry__dist_std_20` | 1.79 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.60 ✅ |
| `ma_cross_context__adx_14` | 1.44 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.42 ✅ |
| `ma_cross_context__di_plus` | 1.28 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.26 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.23 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.17 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.16 ✅ |
| `ma_geometry__body_to_range` | 1.04 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01621, top_mi=0.0639, max_vif=3.10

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

![joint_ma_cross_context_cusum_fill_pos_s](plots/joint_ma_cross_context_cusum_fill_pos_s.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
