# Feature Lab: pp_bch_ch_tp12

**Target:** `ma_cross_outcome` {'horizon': 12, 'sl_mult': 2.5, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__cusum_net_f` | 0.02449 | 0.0100 |
| 2 | `ma_cross_context__parkinson_20` | 0.02335 | 0.0204 |
| 3 | `ma_geometry__dist_lag1` | 0.01820 | 0.0025 |
| 4 | `ma_cross_context__cusum_fill_neg_s` | 0.01527 | 0.0029 |
| 5 | `ma_cross_context__adx_28` | 0.01352 | 0.0054 |
| 6 | `ma_geometry__dist_lag3` | 0.01292 | 0.0033 |
| 7 | `ma_geometry__prev_state_len` | 0.00995 | 0.0379 |
| 8 | `ma_cross_context__di_ratio` | 0.00915 | 0.0064 |
| 9 | `ma_geometry__bar_range` | 0.00897 | 0.0038 |
| 10 | `ma_geometry__body` | 0.00856 | 0.0017 |
| 11 | `ma_cross_context__adx_rank_200` | 0.00855 | 0.0036 |
| 12 | `ma_cross_context__rvol_ratio_10_50` | 0.00546 | 0.0018 |
| 13 | `ma_geometry__dist_pct` | 0.00533 | 0.0070 |
| 14 | `ma_geometry__upper_wick` | 0.00434 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag1` | 7.45 ⚠️ |
| `ma_geometry__dist_lag3` | 5.95 ⚠️ |
| `ma_geometry__body` | 5.08 ⚠️ |
| `ma_geometry__dist_pct` | 3.47 ✅ |
| `ma_cross_context__adx_28` | 1.70 ✅ |
| `ma_cross_context__adx_rank_200` | 1.66 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.59 ✅ |
| `ma_geometry__bar_range` | 1.45 ✅ |
| `ma_cross_context__di_ratio` | 1.44 ✅ |
| `ma_geometry__upper_wick` | 1.35 ✅ |
| `ma_cross_context__cusum_net_f` | 1.28 ✅ |
| `ma_cross_context__parkinson_20` | 1.26 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.23 ✅ |
| `ma_geometry__prev_state_len` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02449, top_mi=0.0379, max_vif=7.45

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

![joint_ma_cross_context_cusum_net_f](plots/joint_ma_cross_context_cusum_net_f.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_dist_lag1](plots/joint_ma_geometry_dist_lag1.png)
