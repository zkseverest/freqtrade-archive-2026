# Feature Lab: t2_ada_slf36_w24

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 12, 'long': 48, 'kind': 'ema'}
**Pair:** `ADA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **89**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__adx_change_1` | 0.01609 | 0.0080 |
| 2 | `ma_geometry__dist_pct_rank_200` | 0.01356 | 0.0920 |
| 3 | `ma_geometry__slope_long_r2_20` | 0.01259 | 0.0021 |
| 4 | `ma_cross_context__bars_since_high_w1` | 0.01012 | 0.0560 |
| 5 | `ma_geometry__dist_max_20` | 0.00905 | 0.0000 |
| 6 | `ma_geometry_ext__px_above_short_frac_20` | 0.00572 | 0.0097 |
| 7 | `ma_cross_context__cusum_net_f` | 0.00572 | 0.0358 |
| 8 | `ma_geometry__slope_short_streak` | 0.00493 | 0.0989 |
| 9 | `ma_geometry__dist_std_20` | 0.00482 | 0.0000 |
| 10 | `ma_geometry__lower_wick` | 0.00437 | 0.0000 |
| 11 | `ma_geometry__slope_short_r2_10` | 0.00395 | 0.0000 |
| 12 | `ma_cross_context__atr_ratio_7_28` | 0.00371 | 0.0256 |
| 13 | `ma_geometry_ext__short_vs_mid` | 0.00233 | 0.0050 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_max_20` | 8.59 ⚠️ |
| `ma_geometry_ext__short_vs_mid` | 7.64 ⚠️ |
| `ma_geometry__slope_short_streak` | 4.53 ✅ |
| `ma_geometry__dist_std_20` | 3.16 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.70 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.45 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.44 ✅ |
| `ma_cross_context__adx_change_1` | 1.36 ✅ |
| `ma_cross_context__cusum_net_f` | 1.32 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.31 ✅ |
| `ma_geometry__lower_wick` | 1.23 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.23 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01609, top_mi=0.0989, max_vif=8.59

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

![joint_ma_geometry_dist_pct_rank_200](plots/joint_ma_geometry_dist_pct_rank_200.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
