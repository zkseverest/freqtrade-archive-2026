# Feature Lab: pp_hbar_fa_r12

**Target:** `ma_cross_outcome` {'horizon': 12, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__range_w1` | 0.00582 | 0.0131 |
| 2 | `ma_cross_context__cusum_fill_pos_s` | 0.00573 | 0.0222 |
| 3 | `ma_cross_context__bb_width_rank_200` | 0.00465 | 0.0603 |
| 4 | `ma_cross_context__parkinson_20` | 0.00426 | 0.5988 |
| 5 | `ma_cross_context__vol_rank_200` | 0.00388 | 0.1851 |
| 6 | `ma_cross_context__di_ratio` | 0.00385 | 0.0462 |
| 7 | `ma_geometry__slope_long_r2_20` | 0.00299 | 0.0101 |
| 8 | `ma_geometry__px_vs_long_pct` | 0.00278 | 0.0342 |
| 9 | `ma_cross_context__bb_pos_20` | 0.00275 | 0.0137 |
| 10 | `ma_cross_context__adx_fast_slow` | 0.00274 | 0.0284 |
| 11 | `ma_cross_context__adx_slope_5` | 0.00256 | 0.0116 |
| 12 | `ma_geometry__dist_min_20` | 0.00253 | 0.0117 |
| 13 | `ma_cross_context__pos_in_w2` | 0.00225 | 0.0106 |
| 14 | `ma_cross_context__dist_high_w1` | 0.00206 | 0.0308 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_high_w1` | 4.90 ✅ |
| `ma_cross_context__bb_pos_20` | 3.63 ✅ |
| `ma_geometry__px_vs_long_pct` | 2.80 ✅ |
| `ma_cross_context__vol_rank_200` | 2.72 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.65 ✅ |
| `ma_cross_context__range_w1` | 2.60 ✅ |
| `ma_cross_context__pos_in_w2` | 2.58 ✅ |
| `ma_geometry__dist_min_20` | 2.43 ✅ |
| `ma_cross_context__di_ratio` | 2.35 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.64 ✅ |
| `ma_cross_context__parkinson_20` | 1.48 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.24 ✅ |
| `ma_cross_context__adx_slope_5` | 1.20 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.16 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00582, top_mi=0.5988, max_vif=4.90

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

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_cross_context_cusum_fill_pos_s](plots/joint_ma_cross_context_cusum_fill_pos_s.png)

![joint_ma_cross_context_range_w1](plots/joint_ma_cross_context_range_w1.png)
