# Feature Lab: fn3_1INCH_slf

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'sl_first', 'short': 8, 'long': 34, 'kind': 'ema', 'tp_mult': 6.0}
**Pair:** `1INCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.02069 | 0.0246 |
| 2 | `ma_cross_context__adx_change_1` | 0.01151 | 0.0095 |
| 3 | `ma_cross_context__vol_x_adx` | 0.00980 | 0.0019 |
| 4 | `ma_geometry__bar_range` | 0.00871 | 0.0000 |
| 5 | `ma_geometry__dist_lag5` | 0.00574 | 0.0000 |
| 6 | `ma_geometry__dist_max_20` | 0.00462 | 0.0171 |
| 7 | `ma_geometry__dist_pct_rank_200` | 0.00430 | 0.0000 |
| 8 | `ma_cross_context__cusum_align_f_s` | 0.00376 | 0.0086 |
| 9 | `ma_geometry__upper_wick` | 0.00343 | 0.0361 |
| 10 | `ma_geometry_ext__curv_long_10` | 0.00324 | 0.0000 |
| 11 | `ma_geometry__slope_short_r2_10` | 0.00286 | 0.0000 |
| 12 | `ma_geometry__body` | 0.00283 | 0.0058 |
| 13 | `ma_cross_context__squeeze_age` | 0.00260 | 0.0500 |
| 14 | `ma_geometry__dist_z_50` | 0.00242 | 0.0224 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_max_20` | 3.96 ✅ |
| `ma_geometry_ext__curv_long_10` | 3.53 ✅ |
| `ma_geometry__dist_lag5` | 2.19 ✅ |
| `ma_geometry__dist_z_50` | 2.18 ✅ |
| `ma_geometry__bar_range` | 1.52 ✅ |
| `ma_cross_context__adx_change_1` | 1.50 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.45 ✅ |
| `ma_cross_context__vol_x_adx` | 1.44 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.27 ✅ |
| `ma_cross_context__parkinson_20` | 1.27 ✅ |
| `ma_cross_context__squeeze_age` | 1.24 ✅ |
| `ma_geometry__upper_wick` | 1.19 ✅ |
| `ma_geometry__body` | 1.17 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02069, top_mi=0.0500, max_vif=3.96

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)
