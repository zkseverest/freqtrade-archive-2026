# Feature Lab: t3_atom_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'sma'}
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
| 1 | `ma_cross_context__parkinson_20` | 0.05453 | 0.0000 |
| 2 | `ma_cross_context__vol_x_adx` | 0.02250 | 0.0349 |
| 3 | `ma_cross_context__dist_low_w2` | 0.01970 | 0.0150 |
| 4 | `ma_cross_context__bb_width_rank_200` | 0.01514 | 0.0060 |
| 5 | `ma_geometry__dist_pct_rank_200` | 0.01174 | 0.0000 |
| 6 | `ma_cross_context__bars_since_low_w1` | 0.01133 | 0.0345 |
| 7 | `ma_geometry__slope_long_20` | 0.01101 | 0.0232 |
| 8 | `ma_cross_context__atr_change_10` | 0.00926 | 0.0054 |
| 9 | `ma_cross_context__pos_in_w1` | 0.00638 | 0.0025 |
| 10 | `ma_geometry_ext__mid_vs_long` | 0.00508 | 0.0249 |
| 11 | `ma_cross_context__dist_high_w2` | 0.00362 | 0.0499 |
| 12 | `ma_geometry__dist_z_50` | 0.00330 | 0.0000 |
| 13 | `ma_geometry__bar_above_long` | 0.00293 | 0.0000 |
| 14 | `ma_geometry_ext__curv_long_10` | 0.00206 | 0.0167 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_z_50` | 4.12 ✅ |
| `ma_geometry__slope_long_20` | 4.06 ✅ |
| `ma_cross_context__pos_in_w1` | 3.37 ✅ |
| `ma_geometry__bar_above_long` | 3.00 ✅ |
| `ma_geometry_ext__curv_long_10` | 2.82 ✅ |
| `ma_cross_context__dist_high_w2` | 2.69 ✅ |
| `ma_geometry_ext__mid_vs_long` | 2.39 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.22 ✅ |
| `ma_cross_context__dist_low_w2` | 2.21 ✅ |
| `ma_cross_context__vol_x_adx` | 2.06 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.67 ✅ |
| `ma_cross_context__atr_change_10` | 1.41 ✅ |
| `ma_cross_context__parkinson_20` | 1.34 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.20 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.05453, top_mi=0.0499, max_vif=4.12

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

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)
