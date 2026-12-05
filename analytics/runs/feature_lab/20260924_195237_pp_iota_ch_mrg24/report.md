# Feature Lab: pp_iota_ch_mrg24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'margin', 'tp_mult': 4.0, 'short': 20, 'long': 100, 'kind': 'wma'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.04098 | 0.0529 |
| 2 | `ma_geometry__dist_min_20` | 0.01287 | 0.0768 |
| 3 | `ma_cross_context__bars_since_high_w1` | 0.01208 | 0.0535 |
| 4 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00907 | 0.0336 |
| 5 | `ma_geometry__dist_pct_rank_200` | 0.00794 | 0.0000 |
| 6 | `ma_geometry__slope_long_3` | 0.00390 | 0.0000 |
| 7 | `ma_cross_context__cusum_fill_pos_f` | 0.00356 | 0.0145 |
| 8 | `ma_cross_context__rvol_ratio_10_50` | 0.00356 | 0.0688 |
| 9 | `ma_geometry__slope_short_r2_10` | 0.00274 | 0.0847 |
| 10 | `ma_cross_context__gap_high_w1_m1` | 0.00254 | 0.0122 |
| 11 | `ma_geometry_ext__bars_to_cross_est` | 0.00235 | 0.0958 |
| 12 | `ma_geometry_ext__xlong_slope_20` | 0.00224 | 0.0051 |
| 13 | `ma_geometry__n_cross_100` | 0.00217 | 0.0366 |
| 14 | `ma_cross_context__adx_change_1` | 0.00158 | 0.0360 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__gap_high_w1_m1` | 4.72 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 4.40 ✅ |
| `ma_cross_context__vol_rank_200` | 1.87 ✅ |
| `ma_geometry__dist_min_20` | 1.65 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.60 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.42 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.39 ✅ |
| `ma_geometry__n_cross_100` | 1.26 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.24 ✅ |
| `ma_geometry__slope_long_3` | 1.23 ✅ |
| `ma_cross_context__adx_change_1` | 1.16 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.14 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.10 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04098, top_mi=0.0958, max_vif=4.72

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_dist_min_20](plots/joint_ma_geometry_dist_min_20.png)
