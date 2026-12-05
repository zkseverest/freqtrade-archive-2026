# Feature Lab: pp_bch_fa_tp12

**Target:** `ma_cross_outcome` {'horizon': 12, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__adx_rank_200` | 0.01666 | 0.0138 |
| 2 | `ma_geometry__dist_lag1` | 0.01179 | 0.0077 |
| 3 | `ma_cross_context__cusum_fill_neg_s` | 0.01137 | 0.0021 |
| 4 | `ma_geometry__dist_max_20` | 0.01006 | 0.0054 |
| 5 | `ma_cross_context__di_ratio` | 0.00747 | 0.0004 |
| 6 | `ma_cross_context__rvol_ratio_10_50` | 0.00712 | 0.0055 |
| 7 | `ma_cross_context__cusum_net_f` | 0.00587 | 0.0130 |
| 8 | `ma_cross_context__adx_fast_slow` | 0.00521 | 0.0020 |
| 9 | `ma_geometry__slope_short_streak` | 0.00506 | 0.0187 |
| 10 | `ma_cross_context__dist_high_w1` | 0.00445 | 0.0014 |
| 11 | `ma_cross_context__dist_high_m1` | 0.00391 | 0.0024 |
| 12 | `ma_geometry_ext__px_above_short_frac_20` | 0.00356 | 0.0247 |
| 13 | `ma_geometry__upper_wick` | 0.00356 | 0.0000 |
| 14 | `ma_geometry__dist_min_20` | 0.00335 | 0.0209 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_high_w1` | 2.60 ✅ |
| `ma_cross_context__di_ratio` | 2.32 ✅ |
| `ma_geometry__dist_min_20` | 2.14 ✅ |
| `ma_geometry__dist_lag1` | 1.83 ✅ |
| `ma_geometry__dist_max_20` | 1.65 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.47 ✅ |
| `ma_cross_context__adx_rank_200` | 1.37 ✅ |
| `ma_cross_context__dist_high_m1` | 1.29 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.29 ✅ |
| `ma_cross_context__cusum_net_f` | 1.28 ✅ |
| `ma_geometry__slope_short_streak` | 1.26 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.26 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.20 ✅ |
| `ma_geometry__upper_wick` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01666, top_mi=0.0247, max_vif=2.60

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

![joint_ma_cross_context_adx_rank_200](plots/joint_ma_cross_context_adx_rank_200.png)

![joint_ma_cross_context_cusum_fill_neg_s](plots/joint_ma_cross_context_cusum_fill_neg_s.png)

![joint_ma_geometry_dist_lag1](plots/joint_ma_geometry_dist_lag1.png)
