# Feature Lab: t2_ada_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 12, 'long': 48, 'kind': 'ema'}
**Pair:** `ADA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **88**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.02431 | 0.1467 |
| 2 | `ma_geometry__body_to_range` | 0.01829 | 0.0168 |
| 3 | `ma_cross_context__adx_change_1` | 0.01684 | 0.0647 |
| 4 | `ma_cross_context__bars_since_high_w1` | 0.00943 | 0.0173 |
| 5 | `ma_cross_context__adx_rank_200` | 0.00843 | 0.0047 |
| 6 | `ma_cross_context__gap_high_w1_m1` | 0.00708 | 0.0616 |
| 7 | `ma_geometry_ext__px_vs_xlong` | 0.00697 | 0.0403 |
| 8 | `ma_geometry__lower_wick` | 0.00563 | 0.0414 |
| 9 | `ma_geometry_ext__short_vs_mid` | 0.00549 | 0.0023 |
| 10 | `ma_cross_context__atr_change_10` | 0.00517 | 0.0010 |
| 11 | `ma_cross_context__bb_width_rank_200` | 0.00483 | 0.0341 |
| 12 | `ma_cross_context__atr_ratio_7_28` | 0.00466 | 0.0098 |
| 13 | `ma_geometry__bar_range` | 0.00381 | 0.0000 |
| 14 | `ma_cross_context__cusum_net_s` | 0.00353 | 0.0918 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__atr_ratio_7_28` | 3.48 ✅ |
| `ma_cross_context__atr_change_10` | 3.11 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 2.39 ✅ |
| `ma_geometry_ext__short_vs_mid` | 2.29 ✅ |
| `ma_geometry__bar_range` | 2.27 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 2.17 ✅ |
| `ma_geometry__lower_wick` | 2.01 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.99 ✅ |
| `ma_geometry__body_to_range` | 1.82 ✅ |
| `ma_cross_context__cusum_net_s` | 1.76 ✅ |
| `ma_cross_context__adx_rank_200` | 1.50 ✅ |
| `ma_cross_context__adx_change_1` | 1.42 ✅ |
| `ma_cross_context__parkinson_20` | 1.29 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.19 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02431, top_mi=0.1467, max_vif=3.48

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

![joint_ma_cross_context_adx_change_1](plots/joint_ma_cross_context_adx_change_1.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)
