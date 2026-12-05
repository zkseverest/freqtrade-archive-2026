# Feature Lab: t3_1000shib_mae24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'sma'}
**Pair:** `1000SHIB/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_rank_200` | 0.01794 | 0.0335 |
| 2 | `ma_cross_context__parkinson_20` | 0.01450 | 0.0253 |
| 3 | `ma_cross_context__gap_low_w1_m1` | 0.00869 | 0.0022 |
| 4 | `ma_cross_context__dist_high_w2` | 0.00752 | 0.0380 |
| 5 | `ma_cross_context__di_minus` | 0.00742 | 0.0264 |
| 6 | `ma_geometry__dist_acc` | 0.00684 | 0.0221 |
| 7 | `ma_cross_context__dist_high_w1` | 0.00616 | 0.0073 |
| 8 | `ma_geometry__dist_min_20` | 0.00536 | 0.0000 |
| 9 | `ma_geometry__dist_std_20` | 0.00493 | 0.0000 |
| 10 | `ma_cross_context__bb_width_rank_200` | 0.00346 | 0.0345 |
| 11 | `ma_cross_context__gap_high_w1_m1` | 0.00268 | 0.0261 |
| 12 | `ma_geometry_ext__px_above_short_frac_20` | 0.00244 | 0.0249 |
| 13 | `ma_cross_context__adx_slope_5` | 0.00244 | 0.0064 |
| 14 | `ma_cross_context__range_w1` | 0.00243 | 0.0109 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_high_w1` | 3.65 ✅ |
| `ma_cross_context__vol_rank_200` | 3.26 ✅ |
| `ma_cross_context__range_w1` | 3.04 ✅ |
| `ma_cross_context__bb_width_rank_200` | 3.03 ✅ |
| `ma_geometry__dist_min_20` | 2.56 ✅ |
| `ma_geometry__dist_std_20` | 2.54 ✅ |
| `ma_cross_context__dist_high_w2` | 2.27 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.83 ✅ |
| `ma_cross_context__di_minus` | 1.61 ✅ |
| `ma_cross_context__parkinson_20` | 1.55 ✅ |
| `ma_geometry__dist_acc` | 1.33 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.32 ✅ |
| `ma_cross_context__adx_slope_5` | 1.25 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01794, top_mi=0.0380, max_vif=3.65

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
