# Feature Lab: t2_avax_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `AVAX/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__vol_rank_200` | 0.01878 | 0.0467 |
| 2 | `ma_geometry__slope_long_r2_20` | 0.01874 | 0.0254 |
| 3 | `ma_geometry__approach_gap` | 0.01775 | 0.0000 |
| 4 | `ma_geometry__body` | 0.01674 | 0.0000 |
| 5 | `ma_cross_context__parkinson_20` | 0.01437 | 0.0300 |
| 6 | `ma_cross_context__squeeze_age` | 0.01319 | 0.0315 |
| 7 | `ma_cross_context__adx_slope_5` | 0.00873 | 0.0079 |
| 8 | `ma_cross_context__di_plus` | 0.00743 | 0.0149 |
| 9 | `ma_geometry__upper_wick` | 0.00731 | 0.0000 |
| 10 | `ma_geometry__prev_state_len` | 0.00608 | 0.0000 |
| 11 | `ma_geometry__dist_lag5` | 0.00557 | 0.0000 |
| 12 | `ma_cross_context__bb_width_rank_200` | 0.00415 | 0.0000 |
| 13 | `ma_geometry__bar_range` | 0.00398 | 0.0165 |
| 14 | `ma_geometry__efficiency_20` | 0.00341 | 0.0044 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__di_plus` | 3.05 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.87 ✅ |
| `ma_cross_context__vol_rank_200` | 2.61 ✅ |
| `ma_geometry__dist_lag5` | 2.12 ✅ |
| `ma_geometry__prev_state_len` | 1.78 ✅ |
| `ma_geometry__body` | 1.61 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.57 ✅ |
| `ma_cross_context__squeeze_age` | 1.57 ✅ |
| `ma_cross_context__parkinson_20` | 1.48 ✅ |
| `ma_geometry__bar_range` | 1.47 ✅ |
| `ma_geometry__approach_gap` | 1.42 ✅ |
| `ma_geometry__efficiency_20` | 1.39 ✅ |
| `ma_cross_context__adx_slope_5` | 1.19 ✅ |
| `ma_geometry__upper_wick` | 1.15 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01878, top_mi=0.0467, max_vif=3.05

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_approach_gap](plots/joint_ma_geometry_approach_gap.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
