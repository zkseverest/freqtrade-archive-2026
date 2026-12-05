# Feature Lab: pp_iota_fa_r12

**Target:** `ma_cross_outcome` {'horizon': 12, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__gap_low_w1_m1` | 0.01584 | 0.0190 |
| 2 | `ma_geometry_ext__bars_to_cross_est` | 0.00672 | 0.0223 |
| 3 | `ma_geometry__dist` | 0.00658 | 0.0156 |
| 4 | `ma_cross_context__dist_low_w1` | 0.00583 | 0.0234 |
| 5 | `ma_cross_context__adx_change_1` | 0.00529 | 0.0105 |
| 6 | `ma_geometry__body_to_range` | 0.00516 | 0.0146 |
| 7 | `ma_cross_context__cusum_fill_pos_f` | 0.00412 | 0.0307 |
| 8 | `ma_cross_context__pos_in_m1` | 0.00292 | 0.0055 |
| 9 | `ma_geometry__upper_wick` | 0.00272 | 0.0082 |
| 10 | `ma_cross_context__adx_28` | 0.00243 | 0.0004 |
| 11 | `ma_geometry_ext__slope_rank_short_100` | 0.00202 | 0.0110 |
| 12 | `ma_cross_context__dist_low_w2` | 0.00161 | 0.0383 |
| 13 | `ma_cross_context__vol_x_adx` | 0.00142 | 0.0504 |
| 14 | `ma_geometry__prev_state_len` | 0.00141 | 0.0048 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_low_w2` | 2.98 ✅ |
| `ma_geometry__dist` | 2.93 ✅ |
| `ma_geometry_ext__slope_rank_short_100` | 2.88 ✅ |
| `ma_cross_context__dist_low_w1` | 2.83 ✅ |
| `ma_cross_context__pos_in_m1` | 2.41 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 2.26 ✅ |
| `ma_cross_context__adx_28` | 1.91 ✅ |
| `ma_cross_context__vol_x_adx` | 1.84 ✅ |
| `ma_cross_context__adx_change_1` | 1.37 ✅ |
| `ma_geometry__body_to_range` | 1.25 ✅ |
| `ma_geometry__upper_wick` | 1.23 ✅ |
| `ma_geometry__prev_state_len` | 1.19 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.13 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01584, top_mi=0.0504, max_vif=2.98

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

![joint_ma_cross_context_gap_low_w1_m1](plots/joint_ma_cross_context_gap_low_w1_m1.png)

![joint_ma_geometry_dist](plots/joint_ma_geometry_dist.png)

![joint_ma_geometry_ext_bars_to_cross_est](plots/joint_ma_geometry_ext_bars_to_cross_est.png)
