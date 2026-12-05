# Feature Lab: pp_iota_ch_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 20, 'long': 100, 'kind': 'wma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__cusum_net_f` | 0.04414 | 0.0862 |
| 2 | `ma_cross_context__bars_since_high_w1` | 0.03947 | 0.0680 |
| 3 | `ma_cross_context__di_plus` | 0.00445 | 0.0613 |
| 4 | `ma_cross_context__adx_rank_200` | 0.00435 | 0.0042 |
| 5 | `ma_cross_context__dist_low_w1` | 0.00410 | 0.0015 |
| 6 | `ma_geometry__approach_gap` | 0.00371 | 0.0000 |
| 7 | `ma_geometry__dist_lag1` | 0.00300 | 0.0287 |
| 8 | `ma_geometry__body_to_range` | 0.00299 | 0.0562 |
| 9 | `ma_geometry__slope_long_20` | 0.00294 | 0.0000 |
| 10 | `ma_geometry__n_cross_50` | 0.00279 | 0.0566 |
| 11 | `ma_geometry__slope_short_r2_10` | 0.00262 | 0.0000 |
| 12 | `ma_geometry__n_cross_100` | 0.00125 | 0.0000 |
| 13 | `ma_geometry__lower_wick` | 0.00118 | 0.0000 |
| 14 | `ma_geometry_ext__ribbon_width` | 0.00115 | 0.0053 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_low_w1` | 3.65 ✅ |
| `ma_geometry__dist_lag1` | 3.48 ✅ |
| `ma_cross_context__di_plus` | 3.35 ✅ |
| `ma_geometry__n_cross_100` | 2.36 ✅ |
| `ma_geometry__slope_long_20` | 2.23 ✅ |
| `ma_geometry__n_cross_50` | 2.20 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.88 ✅ |
| `ma_geometry__lower_wick` | 1.35 ✅ |
| `ma_geometry__body_to_range` | 1.32 ✅ |
| `ma_cross_context__cusum_net_f` | 1.26 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.24 ✅ |
| `ma_geometry__approach_gap` | 1.23 ✅ |
| `ma_cross_context__adx_rank_200` | 1.19 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.16 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04414, top_mi=0.0862, max_vif=3.65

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

![joint_ma_cross_context_bars_since_high_w1](plots/joint_ma_cross_context_bars_since_high_w1.png)

![joint_ma_cross_context_cusum_net_f](plots/joint_ma_cross_context_cusum_net_f.png)

![joint_ma_cross_context_di_plus](plots/joint_ma_cross_context_di_plus.png)
