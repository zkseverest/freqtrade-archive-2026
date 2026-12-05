# Feature Lab: pp_bch_fa_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__dist_pct` | 0.00799 | 0.0725 |
| 2 | `ma_cross_context__cusum_bars_since_s` | 0.00797 | 0.0536 |
| 3 | `ma_geometry__dist_lag1` | 0.00640 | 0.0171 |
| 4 | `ma_cross_context__pos_in_m1` | 0.00608 | 0.0174 |
| 5 | `ma_geometry__dist_z_50` | 0.00584 | 0.0356 |
| 6 | `ma_cross_context__range_m1_over_w1` | 0.00538 | 0.0701 |
| 7 | `ma_cross_context__bars_since_high_w1` | 0.00531 | 0.0429 |
| 8 | `ma_geometry_ext__curv_long_10` | 0.00515 | 0.0328 |
| 9 | `ma_cross_context__range_w1` | 0.00459 | 0.0324 |
| 10 | `ma_geometry_ext__px_vs_xlong` | 0.00451 | 0.0242 |
| 11 | `ma_geometry__dist_min_20` | 0.00444 | 0.0454 |
| 12 | `ma_cross_context__adx_14` | 0.00367 | 0.0222 |
| 13 | `ma_geometry__dist_lag3` | 0.00303 | 0.0210 |
| 14 | `ma_cross_context__atr_ratio_7_28` | 0.00292 | 0.0437 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag3` | 7.21 ⚠️ |
| `ma_geometry_ext__px_vs_xlong` | 5.08 ⚠️ |
| `ma_geometry__dist_lag1` | 5.04 ⚠️ |
| `ma_geometry__dist_pct` | 3.68 ✅ |
| `ma_geometry__dist_min_20` | 3.38 ✅ |
| `ma_geometry_ext__curv_long_10` | 3.22 ✅ |
| `ma_geometry__dist_z_50` | 3.21 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.99 ✅ |
| `ma_cross_context__range_w1` | 1.93 ✅ |
| `ma_cross_context__pos_in_m1` | 1.89 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.83 ✅ |
| `ma_cross_context__adx_14` | 1.48 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.43 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.34 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00799, top_mi=0.0725, max_vif=7.21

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

![joint_ma_cross_context_cusum_bars_since_s](plots/joint_ma_cross_context_cusum_bars_since_s.png)

![joint_ma_geometry_dist_lag1](plots/joint_ma_geometry_dist_lag1.png)

![joint_ma_geometry_dist_pct](plots/joint_ma_geometry_dist_pct.png)
