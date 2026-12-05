# Feature Lab: pp_near_ch_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__close_pos_in_bar` | 0.02140 | 0.0000 |
| 2 | `ma_cross_context__adx_14` | 0.01057 | 0.0488 |
| 3 | `ma_geometry_ext__slope_rank_short_100` | 0.00838 | 0.0583 |
| 4 | `ma_geometry__dist_z_50` | 0.00829 | 0.0311 |
| 5 | `ma_geometry__dist_pct_rank_200` | 0.00766 | 0.0108 |
| 6 | `ma_cross_context__dist_low_m1` | 0.00697 | 0.0232 |
| 7 | `ma_cross_context__rvol_ratio_10_50` | 0.00623 | 0.0318 |
| 8 | `ma_cross_context__bars_since_high_w1` | 0.00555 | 0.0193 |
| 9 | `ma_cross_context__dist_low_w2` | 0.00474 | 0.0212 |
| 10 | `ma_geometry_ext__ribbon_order` | 0.00297 | 0.0240 |
| 11 | `ma_geometry__efficiency_20` | 0.00237 | 0.0319 |
| 12 | `ma_cross_context__di_ratio` | 0.00235 | 0.0756 |
| 13 | `ma_geometry_ext__curv_short_5` | 0.00202 | 0.0729 |
| 14 | `ma_geometry_ext__ribbon_width` | 0.00199 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__slope_rank_short_100` | 7.28 ⚠️ |
| `ma_geometry__dist_z_50` | 4.19 ✅ |
| `ma_cross_context__di_ratio` | 3.55 ✅ |
| `ma_geometry_ext__curv_short_5` | 3.00 ✅ |
| `ma_cross_context__dist_low_w2` | 2.37 ✅ |
| `ma_geometry_ext__ribbon_order` | 2.01 ✅ |
| `ma_cross_context__dist_low_m1` | 1.75 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.65 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.51 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.50 ✅ |
| `ma_cross_context__adx_14` | 1.46 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.41 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.32 ✅ |
| `ma_geometry__efficiency_20` | 1.26 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02140, top_mi=0.0756, max_vif=7.28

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

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)

![joint_ma_geometry_ext_slope_rank_short_100](plots/joint_ma_geometry_ext_slope_rank_short_100.png)
