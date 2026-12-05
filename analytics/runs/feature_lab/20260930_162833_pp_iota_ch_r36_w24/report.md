# Feature Lab: pp_iota_ch_r36_w24

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 20, 'long': 100, 'kind': 'wma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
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
| 1 | `ma_cross_context__bars_since_high_w1` | 0.03777 | 0.0954 |
| 2 | `ma_geometry__slope_short_r2_10` | 0.02871 | 0.0000 |
| 3 | `ma_geometry__dist_lag5` | 0.02350 | 0.0000 |
| 4 | `ma_cross_context__cusum_net_f` | 0.02320 | 0.0781 |
| 5 | `ma_cross_context__vol_rank_200` | 0.01742 | 0.1337 |
| 6 | `ma_cross_context__di_plus` | 0.01516 | 0.1220 |
| 7 | `ma_cross_context__adx_change_1` | 0.01476 | 0.0160 |
| 8 | `ma_geometry__approach_gap` | 0.01205 | 0.0000 |
| 9 | `ma_geometry__slope_long_r2_20` | 0.00782 | 0.0000 |
| 10 | `ma_cross_context__adx_14` | 0.00505 | 0.0267 |
| 11 | `ma_cross_context__adx_28` | 0.00464 | 0.0002 |
| 12 | `ma_geometry__close_pos_in_bar` | 0.00356 | 0.0278 |
| 13 | `ma_geometry__dist_lag1` | 0.00329 | 0.0000 |
| 14 | `ma_cross_context__squeeze_age` | 0.00313 | 0.0447 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag1` | 4.23 ✅ |
| `ma_geometry__dist_lag5` | 3.79 ✅ |
| `ma_cross_context__di_plus` | 3.25 ✅ |
| `ma_cross_context__adx_14` | 1.95 ✅ |
| `ma_cross_context__adx_28` | 1.82 ✅ |
| `ma_geometry__approach_gap` | 1.57 ✅ |
| `ma_cross_context__vol_rank_200` | 1.50 ✅ |
| `ma_cross_context__cusum_net_f` | 1.45 ✅ |
| `ma_cross_context__adx_change_1` | 1.43 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.28 ✅ |
| `ma_cross_context__squeeze_age` | 1.27 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.27 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.21 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03777, top_mi=0.1337, max_vif=4.23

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

![joint_ma_geometry_dist_lag5](plots/joint_ma_geometry_dist_lag5.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
