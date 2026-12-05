# Feature Lab: t3_atom_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'sma'}
**Pair:** `ATOM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_rank_200` | 0.03270 | 0.0472 |
| 2 | `ma_cross_context__dist_low_w1` | 0.02615 | 0.0083 |
| 3 | `ma_cross_context__dist_low_w2` | 0.02581 | 0.0186 |
| 4 | `ma_cross_context__parkinson_20` | 0.02551 | 0.0158 |
| 5 | `ma_cross_context__bb_width_rank_200` | 0.01518 | 0.0183 |
| 6 | `ma_cross_context__pos_in_w1` | 0.01471 | 0.0123 |
| 7 | `ma_cross_context__atr_ratio_7_28` | 0.01262 | 0.0084 |
| 8 | `ma_cross_context__vol_x_adx` | 0.00751 | 0.0282 |
| 9 | `ma_cross_context__bars_since_low_w1` | 0.00649 | 0.0100 |
| 10 | `ma_geometry_ext__mid_vs_long` | 0.00599 | 0.0195 |
| 11 | `ma_geometry__dist_max_20` | 0.00581 | 0.0523 |
| 12 | `ma_geometry__slope_long_r2_20` | 0.00527 | 0.0297 |
| 13 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00501 | 0.0760 |
| 14 | `ma_cross_context__dist_low_m1` | 0.00274 | 0.0062 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_low_w1` | 3.55 ✅ |
| `ma_cross_context__vol_rank_200` | 3.26 ✅ |
| `ma_cross_context__bb_width_rank_200` | 3.09 ✅ |
| `ma_cross_context__dist_low_w2` | 3.01 ✅ |
| `ma_geometry__dist_max_20` | 2.66 ✅ |
| `ma_geometry_ext__mid_vs_long` | 2.56 ✅ |
| `ma_cross_context__pos_in_w1` | 2.44 ✅ |
| `ma_cross_context__vol_x_adx` | 2.41 ✅ |
| `ma_cross_context__dist_low_m1` | 1.99 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.85 ✅ |
| `ma_cross_context__parkinson_20` | 1.49 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.31 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.13 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03270, top_mi=0.0760, max_vif=3.55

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

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
