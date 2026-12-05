# Feature Lab: fn_SOL_sl14

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'margin', 'short': 10, 'long': 50, 'kind': 'ema'}
**Pair:** `SOL/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__dist_lag5` | 0.01487 | 0.0339 |
| 2 | `ma_cross_context__bars_since_low_w1` | 0.01286 | 0.0546 |
| 3 | `ma_geometry__upper_wick` | 0.01157 | 0.0706 |
| 4 | `ma_cross_context__adx_rank_200` | 0.01087 | 0.0221 |
| 5 | `ma_geometry__body_to_range` | 0.00961 | 0.0287 |
| 6 | `ma_cross_context__dist_high_w2` | 0.00959 | 0.0726 |
| 7 | `ma_geometry__dist_z_50` | 0.00940 | 0.0405 |
| 8 | `ma_geometry__lower_wick` | 0.00617 | 0.0466 |
| 9 | `ma_geometry__body` | 0.00443 | 0.0000 |
| 10 | `ma_cross_context__bb_width_20` | 0.00376 | 0.0124 |
| 11 | `ma_geometry__slope_long_r2_20` | 0.00339 | 0.0329 |
| 12 | `ma_geometry__dist` | 0.00270 | 0.0000 |
| 13 | `ma_cross_context__vol_x_adx` | 0.00258 | 0.0008 |
| 14 | `ma_geometry__n_cross_100` | 0.00202 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_x_adx` | 3.67 ✅ |
| `ma_geometry__dist` | 3.13 ✅ |
| `ma_cross_context__adx_rank_200` | 2.93 ✅ |
| `ma_geometry__dist_lag5` | 2.72 ✅ |
| `ma_geometry__dist_z_50` | 2.12 ✅ |
| `ma_geometry__body` | 1.99 ✅ |
| `ma_cross_context__dist_high_w2` | 1.53 ✅ |
| `ma_geometry__body_to_range` | 1.45 ✅ |
| `ma_cross_context__bb_width_20` | 1.45 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.37 ✅ |
| `ma_geometry__upper_wick` | 1.35 ✅ |
| `ma_geometry__lower_wick` | 1.24 ✅ |
| `ma_geometry__n_cross_100` | 1.12 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01487, top_mi=0.0726, max_vif=3.67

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

![joint_ma_cross_context_bars_since_low_w1](plots/joint_ma_cross_context_bars_since_low_w1.png)

![joint_ma_geometry_dist_lag5](plots/joint_ma_geometry_dist_lag5.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
