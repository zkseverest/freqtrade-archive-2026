# Feature Lab: t3_trx_mae8

**Target:** `ma_cross_quality` {'horizon': 8, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_cross_context__dist_high_m1` | 0.01400 | 0.0100 |
| 2 | `ma_cross_context__di_plus` | 0.01184 | 0.0008 |
| 3 | `ma_cross_context__bb_width_rank_200` | 0.00995 | 0.0435 |
| 4 | `ma_geometry__slope_short_r2_10` | 0.00915 | 0.0000 |
| 5 | `ma_cross_context__adx_fast_slow` | 0.00879 | 0.0199 |
| 6 | `ma_geometry__upper_wick` | 0.00631 | 0.0000 |
| 7 | `ma_geometry__bar_range` | 0.00456 | 0.0000 |
| 8 | `ma_cross_context__cusum_fill_pos_s` | 0.00447 | 0.0307 |
| 9 | `ma_geometry__dist_pct_rank_200` | 0.00436 | 0.0000 |
| 10 | `ma_geometry__dist` | 0.00433 | 0.0000 |
| 11 | `ma_geometry__prev_state_len` | 0.00365 | 0.0000 |
| 12 | `ma_geometry__dist_min_20` | 0.00304 | 0.0000 |
| 13 | `ma_cross_context__cusum_fill_neg_s` | 0.00285 | 0.0360 |
| 14 | `ma_geometry__approach_gap` | 0.00272 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist` | 1.97 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.88 ✅ |
| `ma_cross_context__di_plus` | 1.88 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.79 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.68 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.60 ✅ |
| `ma_geometry__bar_range` | 1.45 ✅ |
| `ma_geometry__dist_min_20` | 1.44 ✅ |
| `ma_geometry__approach_gap` | 1.43 ✅ |
| `ma_geometry__upper_wick` | 1.36 ✅ |
| `ma_cross_context__dist_high_m1` | 1.35 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.24 ✅ |
| `ma_geometry__prev_state_len` | 1.16 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01400, top_mi=0.0435, max_vif=1.97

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

![joint_ma_cross_context_di_plus](plots/joint_ma_cross_context_di_plus.png)

![joint_ma_cross_context_dist_high_m1](plots/joint_ma_cross_context_dist_high_m1.png)
