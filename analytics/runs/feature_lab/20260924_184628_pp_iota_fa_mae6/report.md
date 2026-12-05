# Feature Lab: pp_iota_fa_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__gap_low_w1_m1` | 0.01305 | 0.0159 |
| 2 | `ma_cross_context__vol_rank_200` | 0.00823 | 0.0238 |
| 3 | `ma_geometry__slope_long_20` | 0.00799 | 0.0108 |
| 4 | `ma_cross_context__di_plus` | 0.00693 | 0.0106 |
| 5 | `ma_geometry__slope_long_r2_20` | 0.00559 | 0.0166 |
| 6 | `ma_geometry__bar_range` | 0.00491 | 0.0129 |
| 7 | `ma_geometry__dist_min_20` | 0.00470 | 0.0399 |
| 8 | `ma_geometry__efficiency_20` | 0.00458 | 0.0300 |
| 9 | `ma_cross_context__bars_since_high_w1` | 0.00437 | 0.0148 |
| 10 | `ma_geometry_ext__px_vs_mid` | 0.00399 | 0.0000 |
| 11 | `ma_cross_context__di_ratio` | 0.00397 | 0.0466 |
| 12 | `ma_cross_context__parkinson_20` | 0.00389 | 0.0101 |
| 13 | `ma_geometry_ext__slope_short_std_20` | 0.00285 | 0.0031 |
| 14 | `ma_geometry__body_to_range` | 0.00192 | 0.0092 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_min_20` | 7.95 ⚠️ |
| `ma_cross_context__di_ratio` | 7.72 ⚠️ |
| `ma_geometry__slope_long_20` | 7.69 ⚠️ |
| `ma_cross_context__di_plus` | 5.49 ⚠️ |
| `ma_geometry_ext__px_vs_mid` | 2.65 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 2.42 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.86 ✅ |
| `ma_cross_context__vol_rank_200` | 1.54 ✅ |
| `ma_cross_context__parkinson_20` | 1.48 ✅ |
| `ma_geometry__bar_range` | 1.37 ✅ |
| `ma_geometry__efficiency_20` | 1.19 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.16 ✅ |
| `ma_geometry__body_to_range` | 1.15 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01305, top_mi=0.0466, max_vif=7.95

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

![joint_ma_cross_context_gap_low_w1_m1](plots/joint_ma_cross_context_gap_low_w1_m1.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_slope_long_20](plots/joint_ma_geometry_slope_long_20.png)
