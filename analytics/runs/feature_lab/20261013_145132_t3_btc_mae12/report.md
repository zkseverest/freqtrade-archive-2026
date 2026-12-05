# Feature Lab: t3_btc_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `BTC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__vol_x_adx` | 0.05946 | 0.0187 |
| 2 | `ma_cross_context__parkinson_20` | 0.05122 | 0.0051 |
| 3 | `ma_cross_context__atr_change_10` | 0.03446 | 0.0228 |
| 4 | `ma_geometry__slope_short_r2_10` | 0.01824 | 0.0252 |
| 5 | `ma_geometry_ext__ribbon_width` | 0.01819 | 0.0000 |
| 6 | `ma_cross_context__bb_width_20` | 0.01390 | 0.0000 |
| 7 | `ma_cross_context__adx_fast_slow` | 0.01266 | 0.0092 |
| 8 | `ma_geometry__dist_std_20` | 0.00954 | 0.0297 |
| 9 | `ma_cross_context__bb_width_rank_200` | 0.00825 | 0.0418 |
| 10 | `ma_geometry__dist_lag5` | 0.00740 | 0.0212 |
| 11 | `ma_geometry__dist` | 0.00732 | 0.0489 |
| 12 | `ma_geometry__bar_range` | 0.00640 | 0.0848 |
| 13 | `ma_cross_context__adx_28` | 0.00607 | 0.0083 |
| 14 | `ma_geometry__lower_wick` | 0.00568 | 0.0364 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 8.02 ⚠️ |
| `ma_cross_context__parkinson_20` | 5.17 ⚠️ |
| `ma_cross_context__adx_28` | 5.07 ⚠️ |
| `ma_cross_context__adx_fast_slow` | 3.42 ✅ |
| `ma_cross_context__bb_width_rank_200` | 3.32 ✅ |
| `ma_cross_context__vol_x_adx` | 2.95 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.89 ✅ |
| `ma_geometry__dist` | 2.29 ✅ |
| `ma_geometry__dist_lag5` | 2.22 ✅ |
| `ma_geometry__dist_std_20` | 2.05 ✅ |
| `ma_geometry__bar_range` | 1.37 ✅ |
| `ma_geometry__lower_wick` | 1.33 ✅ |
| `ma_cross_context__atr_change_10` | 1.32 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.05946, top_mi=0.0848, max_vif=8.02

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

![joint_ma_cross_context_atr_change_10](plots/joint_ma_cross_context_atr_change_10.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)
