# Feature Lab: t3_atom_mae18

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'sma'}
**Pair:** `ATOM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.09484 | 0.0000 |
| 2 | `ma_cross_context__vol_x_adx` | 0.03637 | 0.0374 |
| 3 | `ma_cross_context__dist_low_w1` | 0.02068 | 0.0073 |
| 4 | `ma_geometry__dist_pct_rank_200` | 0.01158 | 0.0000 |
| 5 | `ma_cross_context__dist_high_w1` | 0.00947 | 0.0021 |
| 6 | `ma_geometry_ext__px_vs_xlong` | 0.00848 | 0.0702 |
| 7 | `ma_cross_context__adx_slope_5` | 0.00728 | 0.0152 |
| 8 | `ma_geometry__slope_long_r2_20` | 0.00589 | 0.0134 |
| 9 | `ma_geometry_ext__px_vs_mid` | 0.00541 | 0.0151 |
| 10 | `ma_cross_context__cusum_rate_96` | 0.00523 | 0.0294 |
| 11 | `ma_geometry_ext__curv_long_10` | 0.00440 | 0.0000 |
| 12 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00415 | 0.0243 |
| 13 | `ma_geometry__bar_above_long` | 0.00384 | 0.0287 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 6.54 ⚠️ |
| `ma_geometry_ext__px_vs_xlong` | 3.97 ✅ |
| `ma_geometry__bar_above_long` | 3.91 ✅ |
| `ma_geometry_ext__curv_long_10` | 3.00 ✅ |
| `ma_cross_context__dist_high_w1` | 2.48 ✅ |
| `ma_cross_context__dist_low_w1` | 2.38 ✅ |
| `ma_cross_context__vol_x_adx` | 1.38 ✅ |
| `ma_cross_context__adx_slope_5` | 1.35 ✅ |
| `ma_cross_context__parkinson_20` | 1.27 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.26 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.18 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.13 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.09484, top_mi=0.0702, max_vif=6.54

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

![joint_ma_cross_context_dist_low_w1](plots/joint_ma_cross_context_dist_low_w1.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)
