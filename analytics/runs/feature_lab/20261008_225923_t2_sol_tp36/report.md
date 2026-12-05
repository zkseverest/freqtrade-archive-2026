# Feature Lab: t2_sol_tp36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 12, 'long': 48, 'kind': 'ema'}
**Pair:** `SOL/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **88**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.07964 | 0.0134 |
| 2 | `ma_geometry__slope_long_10` | 0.02349 | 0.0000 |
| 3 | `ma_cross_context__vol_rank_200` | 0.01644 | 0.0175 |
| 4 | `ma_geometry__dist_std_20` | 0.01616 | 0.0075 |
| 5 | `ma_geometry__dist_lag5` | 0.01397 | 0.0000 |
| 6 | `ma_geometry__slope_long_r2_20` | 0.01382 | 0.0000 |
| 7 | `ma_geometry__dist_min_20` | 0.01357 | 0.0137 |
| 8 | `ma_geometry__dist_lag1` | 0.01271 | 0.0000 |
| 9 | `ma_cross_context__range_w1` | 0.01022 | 0.0174 |
| 10 | `ma_cross_context__adx_slope_5` | 0.00893 | 0.0224 |
| 11 | `ma_cross_context__pos_in_m1` | 0.00749 | 0.0227 |
| 12 | `ma_cross_context__dist_low_m1` | 0.00606 | 0.0244 |
| 13 | `ma_geometry__body` | 0.00578 | 0.0101 |
| 14 | `ma_cross_context__bars_since_low_w1` | 0.00529 | 0.0046 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_min_20` | 7.45 ⚠️ |
| `ma_geometry__dist_lag1` | 5.52 ⚠️ |
| `ma_geometry__dist_lag5` | 4.46 ✅ |
| `ma_geometry__slope_long_10` | 3.10 ✅ |
| `ma_cross_context__pos_in_m1` | 3.01 ✅ |
| `ma_cross_context__dist_low_m1` | 2.79 ✅ |
| `ma_geometry__body` | 2.67 ✅ |
| `ma_geometry__dist_std_20` | 2.36 ✅ |
| `ma_cross_context__vol_rank_200` | 2.02 ✅ |
| `ma_cross_context__parkinson_20` | 1.51 ✅ |
| `ma_cross_context__range_w1` | 1.49 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.32 ✅ |
| `ma_cross_context__adx_slope_5` | 1.09 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.07964, top_mi=0.0244, max_vif=7.45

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

![joint_ma_geometry_slope_long_10](plots/joint_ma_geometry_slope_long_10.png)
