# Feature Lab: t3_xmr_slf48_w24

**Target:** `ma_cross_stop_survival` {'horizon': 48, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `XMR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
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
| 1 | `ma_cross_context__vol_x_adx` | 0.01852 | 0.0316 |
| 2 | `ma_cross_context__parkinson_20` | 0.01691 | 0.0148 |
| 3 | `ma_geometry__slope_short_r2_10` | 0.00980 | 0.0137 |
| 4 | `ma_geometry_ext__curv_short_5` | 0.00651 | 0.0093 |
| 5 | `ma_cross_context__cusum_rate_96` | 0.00650 | 0.0111 |
| 6 | `ma_cross_context__bars_since_low_w1` | 0.00598 | 0.0226 |
| 7 | `ma_cross_context__cusum_fill_neg_f` | 0.00548 | 0.0200 |
| 8 | `ma_cross_context__cusum_fill_neg_s` | 0.00442 | 0.0081 |
| 9 | `ma_cross_context__bb_width_rank_200` | 0.00427 | 0.0251 |
| 10 | `ma_cross_context__dist_low_w2` | 0.00297 | 0.0273 |
| 11 | `ma_geometry__dist_acc` | 0.00290 | 0.0000 |
| 12 | `ma_geometry__dist_min_20` | 0.00215 | 0.0000 |
| 13 | `ma_cross_context__bb_width_20` | 0.00210 | 0.0294 |
| 14 | `ma_cross_context__cusum_align_f_s` | 0.00172 | 0.0052 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 5.62 ⚠️ |
| `ma_cross_context__parkinson_20` | 4.47 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.61 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.83 ✅ |
| `ma_cross_context__vol_x_adx` | 1.81 ✅ |
| `ma_geometry__dist_min_20` | 1.69 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.64 ✅ |
| `ma_cross_context__dist_low_w2` | 1.50 ✅ |
| `ma_geometry_ext__curv_short_5` | 1.38 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.28 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.23 ✅ |
| `ma_geometry__dist_acc` | 1.23 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.09 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01852, top_mi=0.0316, max_vif=5.62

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
