# Feature Lab: pp_hbar_fa_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__cusum_fill_pos_s` | 0.01592 | 0.0203 |
| 2 | `ma_cross_context__vol_rank_200` | 0.01417 | 0.2413 |
| 3 | `ma_cross_context__parkinson_20` | 0.01042 | 0.9268 |
| 4 | `ma_cross_context__bb_width_rank_200` | 0.00542 | 0.1006 |
| 5 | `ma_cross_context__dist_high_w2` | 0.00360 | 0.0143 |
| 6 | `ma_cross_context__cusum_net_s` | 0.00318 | 0.0095 |
| 7 | `ma_cross_context__adx_28` | 0.00234 | 0.0257 |
| 8 | `ma_cross_context__cusum_bars_since_s` | 0.00232 | 0.0607 |
| 9 | `ma_cross_context__di_ratio` | 0.00191 | 0.0178 |
| 10 | `ma_cross_context__range_w1` | 0.00185 | 0.0076 |
| 11 | `ma_geometry__dist_lag3` | 0.00143 | 0.0143 |
| 12 | `ma_cross_context__bb_width_20` | 0.00115 | 0.3950 |
| 13 | `ma_geometry__slope_short_streak` | 0.00104 | 0.0159 |
| 14 | `ma_cross_context__dist_low_w2` | 0.00071 | 0.0119 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_fill_pos_s` | 9.21 ⚠️ |
| `ma_cross_context__cusum_net_s` | 8.75 ⚠️ |
| `ma_cross_context__bb_width_20` | 5.90 ⚠️ |
| `ma_cross_context__parkinson_20` | 4.31 ✅ |
| `ma_cross_context__bb_width_rank_200` | 4.29 ✅ |
| `ma_cross_context__vol_rank_200` | 3.28 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 3.00 ✅ |
| `ma_cross_context__dist_high_w2` | 2.11 ✅ |
| `ma_geometry__dist_lag3` | 1.91 ✅ |
| `ma_cross_context__dist_low_w2` | 1.82 ✅ |
| `ma_cross_context__range_w1` | 1.70 ✅ |
| `ma_cross_context__adx_28` | 1.67 ✅ |
| `ma_cross_context__di_ratio` | 1.57 ✅ |
| `ma_geometry__slope_short_streak` | 1.43 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01592, top_mi=0.9268, max_vif=9.21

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

![joint_ma_cross_context_cusum_fill_pos_s](plots/joint_ma_cross_context_cusum_fill_pos_s.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
