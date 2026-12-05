# Feature Lab: pp_bch_khb_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__dist_low_w2` | 0.02452 | 0.0984 |
| 2 | `ma_cross_context__parkinson_20` | 0.02202 | 0.0557 |
| 3 | `ma_geometry__dist_std_20` | 0.01752 | 0.0000 |
| 4 | `ma_geometry__dist` | 0.01204 | 0.0000 |
| 5 | `ma_geometry__slope_long_r2_20` | 0.01002 | 0.0311 |
| 6 | `ma_geometry__dist_z_50` | 0.00973 | 0.0647 |
| 7 | `ma_cross_context__dist_high_w1` | 0.00913 | 0.0170 |
| 8 | `ma_cross_context__atr_change_10` | 0.00800 | 0.0000 |
| 9 | `ma_cross_context__dist_low_m1` | 0.00770 | 0.0231 |
| 10 | `ma_geometry__prev_state_len` | 0.00662 | 0.0692 |
| 11 | `ma_cross_context__rvol_20` | 0.00578 | 0.0299 |
| 12 | `ma_geometry_ext__dist_curv_10` | 0.00497 | 0.0013 |
| 13 | `ma_geometry_ext__px_vs_xlong` | 0.00480 | 0.0341 |
| 14 | `ma_cross_context__dist_high_w2` | 0.00447 | 0.0312 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_high_w1` | 6.01 ⚠️ |
| `ma_cross_context__rvol_20` | 5.69 ⚠️ |
| `ma_cross_context__parkinson_20` | 5.50 ⚠️ |
| `ma_cross_context__dist_high_w2` | 4.62 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 4.41 ✅ |
| `ma_geometry_ext__dist_curv_10` | 4.08 ✅ |
| `ma_geometry__dist` | 4.06 ✅ |
| `ma_geometry__dist_z_50` | 2.89 ✅ |
| `ma_cross_context__dist_low_w2` | 2.73 ✅ |
| `ma_cross_context__dist_low_m1` | 2.11 ✅ |
| `ma_geometry__dist_std_20` | 1.76 ✅ |
| `ma_geometry__prev_state_len` | 1.48 ✅ |
| `ma_cross_context__atr_change_10` | 1.46 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.20 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02452, top_mi=0.0984, max_vif=6.01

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

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)
