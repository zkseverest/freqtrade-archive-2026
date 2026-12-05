# Feature Lab: pp_near_fa_pct36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'pct', 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.02484 | 0.1974 |
| 2 | `ma_geometry__bar_range` | 0.01521 | 0.0095 |
| 3 | `ma_cross_context__adx_change_1` | 0.01015 | 0.0301 |
| 4 | `ma_cross_context__range_w1` | 0.00997 | 0.0133 |
| 5 | `ma_geometry__body_to_range` | 0.00875 | 0.0343 |
| 6 | `ma_cross_context__dist_high_w2` | 0.00807 | 0.0170 |
| 7 | `ma_geometry__prev_state_len` | 0.00736 | 0.0212 |
| 8 | `ma_geometry_ext__px_above_short_frac_20` | 0.00727 | 0.0813 |
| 9 | `ma_geometry__slope_long_10` | 0.00692 | 0.0163 |
| 10 | `ma_cross_context__adx_slope_5` | 0.00683 | 0.0360 |
| 11 | `ma_cross_context__bb_width_rank_200` | 0.00445 | 0.1156 |
| 12 | `ma_cross_context__cusum_net_f` | 0.00366 | 0.0469 |
| 13 | `ma_cross_context__adx_fast_slow` | 0.00348 | 0.0406 |
| 14 | `ma_cross_context__bb_width_20` | 0.00311 | 0.4501 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_rank_200` | 3.16 ✅ |
| `ma_cross_context__bb_width_20` | 2.18 ✅ |
| `ma_cross_context__vol_rank_200` | 2.15 ✅ |
| `ma_geometry__slope_long_10` | 2.03 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.69 ✅ |
| `ma_cross_context__adx_change_1` | 1.58 ✅ |
| `ma_cross_context__dist_high_w2` | 1.56 ✅ |
| `ma_cross_context__adx_slope_5` | 1.48 ✅ |
| `ma_cross_context__range_w1` | 1.38 ✅ |
| `ma_geometry__bar_range` | 1.37 ✅ |
| `ma_geometry__prev_state_len` | 1.36 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.30 ✅ |
| `ma_geometry__body_to_range` | 1.19 ✅ |
| `ma_cross_context__cusum_net_f` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02484, top_mi=0.4501, max_vif=3.16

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)
