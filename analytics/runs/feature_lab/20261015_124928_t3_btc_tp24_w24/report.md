# Feature Lab: t3_btc_tp24_w24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `BTC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.04094 | 0.0801 |
| 2 | `ma_cross_context__adx_14` | 0.03498 | 0.0048 |
| 3 | `ma_cross_context__adx_slope_5` | 0.01545 | 0.0050 |
| 4 | `ma_cross_context__adx_change_1` | 0.00994 | 0.0106 |
| 5 | `ma_geometry__dist_max_20` | 0.00959 | 0.0000 |
| 6 | `ma_cross_context__adx_28` | 0.00294 | 0.0000 |
| 7 | `ma_geometry_ext__bars_to_cross_est` | 0.00256 | 0.0138 |
| 8 | `ma_geometry_ext__atr_vs_dist` | 0.00239 | 0.0398 |
| 9 | `ma_cross_context__squeeze_age` | 0.00102 | 0.0271 |
| 10 | `ma_geometry__lower_wick` | 0.00098 | 0.0000 |
| 11 | `ma_geometry__dist_min_20` | 0.00074 | 0.0000 |
| 12 | `ma_cross_context__bb_width_rank_200` | 0.00057 | 0.0000 |
| 13 | `ma_cross_context__cusum_dir_agree` | 0.00038 | 0.0283 |
| 14 | `ma_cross_context__atr_change_10` | 0.00026 | 0.0424 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_rank_200` | 3.07 ✅ |
| `ma_cross_context__adx_change_1` | 2.59 ✅ |
| `ma_cross_context__adx_14` | 2.46 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 2.44 ✅ |
| `ma_cross_context__adx_slope_5` | 2.35 ✅ |
| `ma_geometry__dist_min_20` | 1.92 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.89 ✅ |
| `ma_geometry__dist_max_20` | 1.89 ✅ |
| `ma_cross_context__adx_28` | 1.73 ✅ |
| `ma_cross_context__squeeze_age` | 1.47 ✅ |
| `ma_cross_context__parkinson_20` | 1.46 ✅ |
| `ma_cross_context__atr_change_10` | 1.30 ✅ |
| `ma_geometry__lower_wick` | 1.16 ✅ |
| `ma_cross_context__cusum_dir_agree` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04094, top_mi=0.0801, max_vif=3.07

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

![joint_ma_cross_context_adx_slope_5](plots/joint_ma_cross_context_adx_slope_5.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)
