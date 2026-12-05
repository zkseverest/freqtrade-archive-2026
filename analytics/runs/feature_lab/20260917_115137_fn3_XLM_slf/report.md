# Feature Lab: fn3_XLM_slf

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.5, 'mode': 'sl_first', 'short': 10, 'long': 50, 'kind': 'ema', 'tp_mult': 5.0}
**Pair:** `XLM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__bb_width_rank_200` | 0.01616 | 0.0301 |
| 2 | `ma_cross_context__pos_in_w1` | 0.01017 | 0.0425 |
| 3 | `ma_cross_context__dist_high_w1` | 0.00864 | 0.0091 |
| 4 | `ma_geometry__slope_short_r2_10` | 0.00700 | 0.0368 |
| 5 | `ma_cross_context__vol_rank_200` | 0.00507 | 0.0100 |
| 6 | `ma_cross_context__cusum_flips_96` | 0.00296 | 0.0070 |
| 7 | `ma_geometry__dist_pct_rank_200` | 0.00288 | 0.0149 |
| 8 | `ma_cross_context__parkinson_20` | 0.00275 | 0.0075 |
| 9 | `ma_geometry__upper_wick` | 0.00267 | 0.0020 |
| 10 | `ma_geometry__slope_long_r2_20` | 0.00226 | 0.0025 |
| 11 | `ma_cross_context__dist_low_w1` | 0.00222 | 0.0052 |
| 12 | `ma_cross_context__cusum_rate_96` | 0.00215 | 0.0552 |
| 13 | `ma_cross_context__adx_change_1` | 0.00184 | 0.0159 |
| 14 | `ma_geometry__bar_range` | 0.00180 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w1` | 7.23 ⚠️ |
| `ma_cross_context__dist_high_w1` | 3.97 ✅ |
| `ma_cross_context__dist_low_w1` | 2.95 ✅ |
| `ma_cross_context__vol_rank_200` | 2.77 ✅ |
| `ma_cross_context__cusum_rate_96` | 2.53 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.49 ✅ |
| `ma_cross_context__cusum_flips_96` | 2.17 ✅ |
| `ma_geometry__bar_range` | 1.52 ✅ |
| `ma_cross_context__adx_change_1` | 1.51 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.35 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.32 ✅ |
| `ma_cross_context__parkinson_20` | 1.31 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.19 ✅ |
| `ma_geometry__upper_wick` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01616, top_mi=0.0552, max_vif=7.23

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

![joint_ma_cross_context_dist_high_w1](plots/joint_ma_cross_context_dist_high_w1.png)

![joint_ma_cross_context_pos_in_w1](plots/joint_ma_cross_context_pos_in_w1.png)
