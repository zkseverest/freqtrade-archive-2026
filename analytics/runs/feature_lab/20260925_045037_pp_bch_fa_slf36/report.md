# Feature Lab: pp_bch_fa_slf36

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_geometry__dist_std_20` | 0.00947 | 0.0000 |
| 2 | `ma_geometry__body` | 0.00736 | 0.0146 |
| 3 | `ma_cross_context__range_w1` | 0.00521 | 0.0101 |
| 4 | `ma_geometry_ext__curv_long_10` | 0.00459 | 0.0275 |
| 5 | `ma_geometry__dist_lag3` | 0.00413 | 0.0000 |
| 6 | `ma_geometry__dist_lag1` | 0.00389 | 0.0000 |
| 7 | `ma_cross_context__bb_width_rank_200` | 0.00374 | 0.0153 |
| 8 | `ma_geometry_ext__dist_reg_slope_10` | 0.00301 | 0.0202 |
| 9 | `ma_cross_context__adx_28` | 0.00270 | 0.0213 |
| 10 | `ma_cross_context__squeeze_age` | 0.00261 | 0.0095 |
| 11 | `ma_cross_context__bb_pos_20` | 0.00152 | 0.0138 |
| 12 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00082 | 0.0120 |
| 13 | `ma_geometry_ext__slope_short_std_20` | 0.00078 | 0.0104 |
| 14 | `ma_cross_context__cusum_net_s` | 0.00065 | 0.0068 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag3` | 5.27 ⚠️ |
| `ma_geometry__dist_lag1` | 5.02 ⚠️ |
| `ma_geometry__body` | 4.96 ✅ |
| `ma_cross_context__bb_pos_20` | 4.48 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 3.60 ✅ |
| `ma_geometry__dist_std_20` | 3.53 ✅ |
| `ma_geometry_ext__dist_reg_slope_10` | 2.19 ✅ |
| `ma_cross_context__cusum_net_s` | 2.05 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.98 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.65 ✅ |
| `ma_cross_context__range_w1` | 1.54 ✅ |
| `ma_cross_context__adx_28` | 1.47 ✅ |
| `ma_cross_context__squeeze_age` | 1.43 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00947, top_mi=0.0275, max_vif=5.27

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

![joint_ma_cross_context_range_w1](plots/joint_ma_cross_context_range_w1.png)

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)
