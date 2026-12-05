# Feature Lab: fn_OP_sl14

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'margin', 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `OP/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **89**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__dist_lag1` | 0.01097 | 0.0000 |
| 2 | `ma_geometry_ext__bars_since_px_cross_short` | 0.01096 | 0.0858 |
| 3 | `ma_cross_context__adx_14` | 0.00986 | 0.0292 |
| 4 | `ma_cross_context__range_m1_over_w1` | 0.00757 | 0.0378 |
| 5 | `ma_geometry__lower_wick` | 0.00735 | 0.0488 |
| 6 | `ma_geometry__n_cross_100` | 0.00585 | 0.0415 |
| 7 | `ma_cross_context__pos_in_w1` | 0.00488 | 0.0071 |
| 8 | `ma_geometry__slope_long_r2_20` | 0.00332 | 0.0126 |
| 9 | `ma_geometry__n_cross_50` | 0.00327 | 0.0331 |
| 10 | `ma_geometry__slope_long_10` | 0.00310 | 0.0000 |
| 11 | `ma_geometry_ext__ribbon_order` | 0.00292 | 0.0076 |
| 12 | `ma_cross_context__di_agree_dir` | 0.00259 | 0.0001 |
| 13 | `ma_cross_context__adx_rank_200` | 0.00227 | 0.1156 |
| 14 | `ma_cross_context__adx_fast_slow` | 0.00190 | 0.0363 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__adx_rank_200` | 3.11 ✅ |
| `ma_cross_context__adx_14` | 2.92 ✅ |
| `ma_geometry__n_cross_100` | 2.78 ✅ |
| `ma_geometry__n_cross_50` | 2.68 ✅ |
| `ma_geometry__dist_lag1` | 2.48 ✅ |
| `ma_cross_context__pos_in_w1` | 2.19 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.49 ✅ |
| `ma_geometry__slope_long_10` | 1.45 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.43 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.31 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.30 ✅ |
| `ma_geometry_ext__ribbon_order` | 1.30 ✅ |
| `ma_geometry__lower_wick` | 1.11 ✅ |
| `ma_cross_context__di_agree_dir` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01097, top_mi=0.1156, max_vif=3.11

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

![joint_ma_cross_context_adx_14](plots/joint_ma_cross_context_adx_14.png)

![joint_ma_geometry_dist_lag1](plots/joint_ma_geometry_dist_lag1.png)

![joint_ma_geometry_ext_bars_since_px_cross_short](plots/joint_ma_geometry_ext_bars_since_px_cross_short.png)
