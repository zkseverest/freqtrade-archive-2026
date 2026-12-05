# Feature Lab: t3_btc_tp36_w24

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 10, 'long': 50, 'kind': 'sma'}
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
| 1 | `ma_cross_context__adx_14` | 0.01875 | 0.0057 |
| 2 | `ma_cross_context__bars_since_low_w1` | 0.01806 | 0.0039 |
| 3 | `ma_geometry__slope_short_streak` | 0.01590 | 0.0454 |
| 4 | `ma_cross_context__adx_slope_5` | 0.01464 | 0.0090 |
| 5 | `ma_geometry__dist_max_20` | 0.01303 | 0.0000 |
| 6 | `ma_cross_context__adx_change_1` | 0.01208 | 0.0160 |
| 7 | `ma_cross_context__vol_rank_200` | 0.00664 | 0.0083 |
| 8 | `ma_cross_context__atr_change_10` | 0.00489 | 0.0122 |
| 9 | `ma_geometry__slope_short_r2_10` | 0.00488 | 0.0000 |
| 10 | `ma_geometry__slope_long_r2_20` | 0.00302 | 0.0000 |
| 11 | `ma_geometry__dist_acc` | 0.00249 | 0.0320 |
| 12 | `ma_cross_context__break_w1_x_dir` | 0.00217 | 0.0663 |
| 13 | `ma_cross_context__adx_rank_200` | 0.00200 | 0.0121 |
| 14 | `ma_cross_context__bb_width_20` | 0.00179 | 0.0215 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__adx_14` | 4.15 ✅ |
| `ma_cross_context__adx_rank_200` | 3.36 ✅ |
| `ma_cross_context__adx_change_1` | 2.58 ✅ |
| `ma_geometry__dist_max_20` | 2.26 ✅ |
| `ma_cross_context__adx_slope_5` | 2.23 ✅ |
| `ma_geometry__slope_short_streak` | 2.14 ✅ |
| `ma_cross_context__bb_width_20` | 1.93 ✅ |
| `ma_cross_context__vol_rank_200` | 1.86 ✅ |
| `ma_cross_context__atr_change_10` | 1.37 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.37 ✅ |
| `ma_cross_context__break_w1_x_dir` | 1.37 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.24 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.10 ✅ |
| `ma_geometry__dist_acc` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01875, top_mi=0.0663, max_vif=4.15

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

![joint_ma_cross_context_bars_since_low_w1](plots/joint_ma_cross_context_bars_since_low_w1.png)

![joint_ma_geometry_slope_short_streak](plots/joint_ma_geometry_slope_short_streak.png)
