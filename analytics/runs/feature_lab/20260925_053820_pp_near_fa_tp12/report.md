# Feature Lab: pp_near_fa_tp12

**Target:** `ma_cross_outcome` {'horizon': 12, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__atr_change_10` | 0.01145 | 0.0098 |
| 2 | `ma_cross_context__atr_ratio_7_28` | 0.01023 | 0.0060 |
| 3 | `ma_geometry__slope_short_10` | 0.00675 | 0.0103 |
| 4 | `ma_cross_context__pos_in_m1` | 0.00623 | 0.0072 |
| 5 | `ma_geometry__dist_pct` | 0.00573 | 0.0051 |
| 6 | `ma_cross_context__cusum_net_s` | 0.00560 | 0.0137 |
| 7 | `ma_cross_context__squeeze_age` | 0.00538 | 0.0212 |
| 8 | `ma_geometry__dist_min_20` | 0.00515 | 0.0000 |
| 9 | `ma_geometry_ext__atr_vs_dist` | 0.00485 | 0.0156 |
| 10 | `ma_cross_context__dist_low_w2` | 0.00442 | 0.0083 |
| 11 | `ma_geometry_ext__px_vs_xlong` | 0.00429 | 0.0141 |
| 12 | `ma_cross_context__adx_28` | 0.00395 | 0.0079 |
| 13 | `ma_cross_context__adx_fast_slow` | 0.00326 | 0.0031 |
| 14 | `ma_geometry__slope_long_3` | 0.00291 | 0.0101 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 5.78 ⚠️ |
| `ma_cross_context__atr_change_10` | 3.25 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 3.12 ✅ |
| `ma_geometry__slope_long_3` | 2.63 ✅ |
| `ma_geometry__dist_min_20` | 2.59 ✅ |
| `ma_geometry__dist_pct` | 2.27 ✅ |
| `ma_cross_context__dist_low_w2` | 2.15 ✅ |
| `ma_cross_context__cusum_net_s` | 2.09 ✅ |
| `ma_cross_context__pos_in_m1` | 1.83 ✅ |
| `ma_cross_context__adx_28` | 1.37 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.32 ✅ |
| `ma_cross_context__squeeze_age` | 1.10 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.06 ✅ |
| `ma_geometry__slope_short_10` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01145, top_mi=0.0212, max_vif=5.78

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

![joint_ma_cross_context_atr_ratio_7_28](plots/joint_ma_cross_context_atr_ratio_7_28.png)

![joint_ma_geometry_slope_short_10](plots/joint_ma_geometry_slope_short_10.png)
