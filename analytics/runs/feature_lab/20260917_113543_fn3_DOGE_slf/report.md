# Feature Lab: fn3_DOGE_slf

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.0, 'mode': 'sl_first', 'short': 10, 'long': 50, 'kind': 'wma', 'tp_mult': 6.0}
**Pair:** `DOGE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_x_adx` | 0.02026 | 0.0187 |
| 2 | `ma_geometry__efficiency_20` | 0.01975 | 0.0146 |
| 3 | `ma_geometry__upper_wick` | 0.01449 | 0.0000 |
| 4 | `ma_geometry_ext__bars_to_cross_est` | 0.01335 | 0.0062 |
| 5 | `ma_cross_context__dist_low_w2` | 0.01313 | 0.0169 |
| 6 | `ma_cross_context__dist_high_w2` | 0.01170 | 0.0127 |
| 7 | `ma_geometry_ext__slope_rank_short_100` | 0.01038 | 0.0180 |
| 8 | `ma_cross_context__parkinson_20` | 0.00975 | 0.0188 |
| 9 | `ma_geometry__slope_long_3` | 0.00937 | 0.0044 |
| 10 | `ma_cross_context__bb_width_20` | 0.00846 | 0.0215 |
| 11 | `ma_cross_context__cusum_fill_neg_f` | 0.00548 | 0.0104 |
| 12 | `ma_cross_context__adx_14` | 0.00429 | 0.0225 |
| 13 | `ma_geometry__close_pos_in_bar` | 0.00411 | 0.0009 |
| 14 | `ma_cross_context__adx_fast_slow` | 0.00319 | 0.0018 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 5.92 ⚠️ |
| `ma_cross_context__parkinson_20` | 5.72 ⚠️ |
| `ma_cross_context__vol_x_adx` | 2.57 ✅ |
| `ma_cross_context__adx_14` | 2.12 ✅ |
| `ma_geometry__slope_long_3` | 1.95 ✅ |
| `ma_cross_context__dist_high_w2` | 1.83 ✅ |
| `ma_geometry_ext__slope_rank_short_100` | 1.51 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.33 ✅ |
| `ma_cross_context__dist_low_w2` | 1.32 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.31 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.20 ✅ |
| `ma_geometry__upper_wick` | 1.18 ✅ |
| `ma_geometry__efficiency_20` | 1.06 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02026, top_mi=0.0225, max_vif=5.92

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

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
