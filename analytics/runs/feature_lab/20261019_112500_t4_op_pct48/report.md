# Feature Lab: t4_op_pct48

**Target:** `ma_cross_outcome` {'horizon': 48, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'pct', 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `OP/USDT:USDT` | **TF:** `2h` | **Range:** `20230101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.00832 | 0.6278 |
| 2 | `ma_cross_context__range_m1_over_w1` | 0.00755 | 0.1141 |
| 3 | `ma_cross_context__atr_ratio_7_28` | 0.00629 | 0.0128 |
| 4 | `ma_cross_context__bb_width_20` | 0.00599 | 0.1894 |
| 5 | `ma_cross_context__adx_change_1` | 0.00403 | 0.0522 |
| 6 | `ma_cross_context__gap_high_w1_m1` | 0.00395 | 0.0729 |
| 7 | `ma_geometry__dist_pct_rank_200` | 0.00358 | 0.0791 |
| 8 | `ma_cross_context__bb_width_rank_200` | 0.00299 | 0.1046 |
| 9 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00246 | 0.0323 |
| 10 | `ma_cross_context__cusum_rate_96` | 0.00239 | 0.1143 |
| 11 | `ma_geometry__slope_short_streak` | 0.00183 | 0.0297 |
| 12 | `ma_cross_context__expansion_age` | 0.00159 | 0.0244 |
| 13 | `ma_geometry_ext__ribbon_order` | 0.00110 | 0.0423 |
| 14 | `ma_cross_context__bars_since_high_w1` | 0.00098 | 0.0247 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 5.11 ⚠️ |
| `ma_cross_context__parkinson_20` | 3.43 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 3.39 ✅ |
| `ma_cross_context__bb_width_rank_200` | 3.20 ✅ |
| `ma_cross_context__range_m1_over_w1` | 2.90 ✅ |
| `ma_geometry_ext__ribbon_order` | 1.81 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.61 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.57 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.54 ✅ |
| `ma_geometry__slope_short_streak` | 1.52 ✅ |
| `ma_cross_context__adx_change_1` | 1.44 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.41 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.35 ✅ |
| `ma_cross_context__expansion_age` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00832, top_mi=0.6278, max_vif=5.11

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

![joint_ma_cross_context_atr_ratio_7_28](plots/joint_ma_cross_context_atr_ratio_7_28.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_range_m1_over_w1](plots/joint_ma_cross_context_range_m1_over_w1.png)
