# Feature Lab: t2_ltc_slf18_w24

**Target:** `ma_cross_stop_survival` {'horizon': 18, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `LTC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_rank_200` | 0.06029 | 0.0652 |
| 2 | `ma_geometry__slope_long_5` | 0.01966 | 0.0413 |
| 3 | `ma_cross_context__dist_high_w1` | 0.01917 | 0.0038 |
| 4 | `ma_cross_context__vol_rank_200` | 0.01594 | 0.0133 |
| 5 | `ma_cross_context__vol_x_adx` | 0.00993 | 0.0137 |
| 6 | `ma_geometry__close_pos_in_bar` | 0.00937 | 0.0000 |
| 7 | `ma_geometry__upper_wick` | 0.00893 | 0.0248 |
| 8 | `ma_cross_context__cusum_fill_neg_f` | 0.00760 | 0.0081 |
| 9 | `ma_cross_context__cusum_rate_96` | 0.00692 | 0.0160 |
| 10 | `ma_geometry__dist_z_50` | 0.00576 | 0.0000 |
| 11 | `ma_geometry_ext__ma_long_env_pos` | 0.00409 | 0.0127 |
| 12 | `ma_cross_context__cusum_fill_pos_s` | 0.00392 | 0.0059 |
| 13 | `ma_cross_context__cusum_bars_since_s` | 0.00342 | 0.0095 |
| 14 | `ma_cross_context__bb_width_20` | 0.00330 | 0.0275 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_rank_200` | 3.78 ✅ |
| `ma_cross_context__vol_rank_200` | 3.28 ✅ |
| `ma_geometry_ext__ma_long_env_pos` | 2.75 ✅ |
| `ma_geometry__slope_long_5` | 2.50 ✅ |
| `ma_geometry__dist_z_50` | 2.20 ✅ |
| `ma_cross_context__dist_high_w1` | 2.15 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 2.13 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 2.08 ✅ |
| `ma_cross_context__vol_x_adx` | 2.07 ✅ |
| `ma_cross_context__bb_width_20` | 2.00 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.58 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.42 ✅ |
| `ma_geometry__upper_wick` | 1.39 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.25 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.06029, top_mi=0.0652, max_vif=3.78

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

![joint_ma_geometry_slope_long_5](plots/joint_ma_geometry_slope_long_5.png)
