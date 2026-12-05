# Feature Lab: t3_xlm_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `XLM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__dist_low_w2` | 0.02470 | 0.0276 |
| 2 | `ma_cross_context__adx_rank_200` | 0.01253 | 0.0244 |
| 3 | `ma_geometry_ext__xlong_slope_20` | 0.01164 | 0.0124 |
| 4 | `ma_geometry_ext__slope_short_std_20` | 0.00996 | 0.0171 |
| 5 | `ma_geometry__prev_state_len` | 0.00913 | 0.0189 |
| 6 | `ma_geometry_ext__dist_curv_10` | 0.00898 | 0.0019 |
| 7 | `ma_geometry__bar_range` | 0.00649 | 0.0253 |
| 8 | `ma_geometry__lower_wick` | 0.00568 | 0.0000 |
| 9 | `ma_geometry__efficiency_20` | 0.00334 | 0.0260 |
| 10 | `ma_geometry__dist_pct_rank_200` | 0.00274 | 0.0000 |
| 11 | `ma_geometry_ext__slope_rank_short_100` | 0.00263 | 0.0075 |
| 12 | `ma_geometry__n_cross_100` | 0.00194 | 0.0000 |
| 13 | `ma_cross_context__vol_rank_200` | 0.00182 | 0.0334 |
| 14 | `ma_geometry__slope_long_20` | 0.00179 | 0.0097 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__slope_rank_short_100` | 4.92 ✅ |
| `ma_geometry_ext__dist_curv_10` | 3.46 ✅ |
| `ma_geometry__slope_long_20` | 2.21 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 1.70 ✅ |
| `ma_geometry__bar_range` | 1.56 ✅ |
| `ma_geometry__prev_state_len` | 1.49 ✅ |
| `ma_geometry__n_cross_100` | 1.48 ✅ |
| `ma_geometry__efficiency_20` | 1.38 ✅ |
| `ma_geometry__lower_wick` | 1.33 ✅ |
| `ma_cross_context__adx_rank_200` | 1.32 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.29 ✅ |
| `ma_cross_context__dist_low_w2` | 1.23 ✅ |
| `ma_cross_context__vol_rank_200` | 1.23 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02470, top_mi=0.0334, max_vif=4.92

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

![joint_ma_cross_context_adx_rank_200](plots/joint_ma_cross_context_adx_rank_200.png)

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_geometry_ext_xlong_slope_20](plots/joint_ma_geometry_ext_xlong_slope_20.png)
