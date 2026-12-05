# Feature Lab: t2_doge_mae24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `DOGE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_x_adx` | 0.01330 | 0.0390 |
| 2 | `ma_cross_context__parkinson_20` | 0.01222 | 0.0353 |
| 3 | `ma_cross_context__vol_rank_200` | 0.01091 | 0.0114 |
| 4 | `ma_cross_context__dist_low_w1` | 0.00829 | 0.0092 |
| 5 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00681 | 0.0104 |
| 6 | `ma_cross_context__bb_width_20` | 0.00590 | 0.0353 |
| 7 | `ma_cross_context__squeeze_age` | 0.00528 | 0.0507 |
| 8 | `ma_cross_context__atr_ratio_7_28` | 0.00510 | 0.0015 |
| 9 | `ma_geometry__slope_short_r2_10` | 0.00367 | 0.0307 |
| 10 | `ma_geometry__slope_long_r2_20` | 0.00362 | 0.0000 |
| 11 | `ma_geometry__upper_wick` | 0.00344 | 0.0577 |
| 12 | `ma_cross_context__adx_change_1` | 0.00342 | 0.0079 |
| 13 | `ma_geometry_ext__xlong_slope_20` | 0.00325 | 0.0453 |
| 14 | `ma_geometry__dist_min_20` | 0.00285 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 6.32 ⚠️ |
| `ma_cross_context__parkinson_20` | 5.83 ⚠️ |
| `ma_cross_context__vol_rank_200` | 3.19 ✅ |
| `ma_cross_context__vol_x_adx` | 2.61 ✅ |
| `ma_geometry__dist_min_20` | 2.27 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 1.87 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.58 ✅ |
| `ma_cross_context__dist_low_w1` | 1.40 ✅ |
| `ma_cross_context__squeeze_age` | 1.38 ✅ |
| `ma_cross_context__adx_change_1` | 1.31 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.29 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.12 ✅ |
| `ma_geometry__upper_wick` | 1.10 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01330, top_mi=0.0577, max_vif=6.32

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)
