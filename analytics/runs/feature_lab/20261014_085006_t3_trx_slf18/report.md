# Feature Lab: t3_trx_slf18

**Target:** `ma_cross_stop_survival` {'horizon': 18, 'sl_mult': 1.5, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_cross_context__dist_high_m1` | 0.00926 | 0.0106 |
| 2 | `ma_cross_context__atr_change_10` | 0.00864 | 0.0037 |
| 3 | `ma_geometry__n_cross_100` | 0.00659 | 0.0340 |
| 4 | `ma_geometry__lower_wick` | 0.00436 | 0.0170 |
| 5 | `ma_cross_context__bb_width_rank_200` | 0.00357 | 0.0182 |
| 6 | `ma_cross_context__cusum_fill_pos_s` | 0.00341 | 0.0066 |
| 7 | `ma_cross_context__bb_width_20` | 0.00335 | 0.0043 |
| 8 | `ma_geometry__slope_long_20` | 0.00266 | 0.0157 |
| 9 | `ma_cross_context__bars_since_high_w1` | 0.00223 | 0.0066 |
| 10 | `ma_geometry_ext__ma_long_env_pos` | 0.00216 | 0.0519 |
| 11 | `ma_cross_context__adx_change_1` | 0.00196 | 0.0084 |
| 12 | `ma_cross_context__cusum_fill_neg_f` | 0.00195 | 0.0013 |
| 13 | `ma_geometry__dist_acc` | 0.00168 | 0.0000 |
| 14 | `ma_cross_context__adx_rank_200` | 0.00164 | 0.0016 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__ma_long_env_pos` | 2.08 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.94 ✅ |
| `ma_geometry__slope_long_20` | 1.83 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.76 ✅ |
| `ma_geometry__dist_acc` | 1.68 ✅ |
| `ma_cross_context__bb_width_20` | 1.56 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.50 ✅ |
| `ma_cross_context__dist_high_m1` | 1.32 ✅ |
| `ma_cross_context__adx_change_1` | 1.31 ✅ |
| `ma_cross_context__adx_rank_200` | 1.30 ✅ |
| `ma_cross_context__atr_change_10` | 1.20 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.17 ✅ |
| `ma_geometry__lower_wick` | 1.13 ✅ |
| `ma_geometry__n_cross_100` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00926, top_mi=0.0519, max_vif=2.08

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

![joint_ma_cross_context_atr_change_10](plots/joint_ma_cross_context_atr_change_10.png)

![joint_ma_cross_context_dist_high_m1](plots/joint_ma_cross_context_dist_high_m1.png)

![joint_ma_geometry_n_cross_100](plots/joint_ma_geometry_n_cross_100.png)
