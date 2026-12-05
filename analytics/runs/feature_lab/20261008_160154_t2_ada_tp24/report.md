# Feature Lab: t2_ada_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 12, 'long': 48, 'kind': 'ema'}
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
| 1 | `ma_geometry__body_to_range` | 0.05117 | 0.0146 |
| 2 | `ma_geometry_ext__slope_short_std_20` | 0.01102 | 0.0094 |
| 3 | `ma_cross_context__parkinson_20` | 0.01029 | 0.0061 |
| 4 | `ma_cross_context__bb_width_rank_200` | 0.00912 | 0.0327 |
| 5 | `ma_cross_context__cusum_net_s` | 0.00632 | 0.0328 |
| 6 | `ma_geometry__n_cross_100` | 0.00581 | 0.0086 |
| 7 | `ma_geometry__slope_long_r2_20` | 0.00342 | 0.0062 |
| 8 | `ma_cross_context__pos_in_m1` | 0.00263 | 0.0032 |
| 9 | `ma_cross_context__cusum_bars_since_f` | 0.00249 | 0.0120 |
| 10 | `ma_geometry__slope_short_r2_10` | 0.00213 | 0.0038 |
| 11 | `ma_geometry_ext__atr_vs_dist` | 0.00210 | 0.0233 |
| 12 | `ma_geometry_ext__bars_to_cross_est` | 0.00162 | 0.0096 |
| 13 | `ma_cross_context__vol_rank_200` | 0.00138 | 0.0159 |
| 14 | `ma_cross_context__adx_change_1` | 0.00070 | 0.0315 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_rank_200` | 4.33 ✅ |
| `ma_cross_context__vol_rank_200` | 3.27 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 2.40 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 2.20 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.75 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.61 ✅ |
| `ma_cross_context__parkinson_20` | 1.51 ✅ |
| `ma_cross_context__adx_change_1` | 1.46 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.33 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.28 ✅ |
| `ma_cross_context__pos_in_m1` | 1.23 ✅ |
| `ma_geometry__body_to_range` | 1.21 ✅ |
| `ma_geometry__n_cross_100` | 1.18 ✅ |
| `ma_cross_context__cusum_net_s` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.05117, top_mi=0.0328, max_vif=4.33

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

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)

![joint_ma_geometry_ext_slope_short_std_20](plots/joint_ma_geometry_ext_slope_short_std_20.png)
