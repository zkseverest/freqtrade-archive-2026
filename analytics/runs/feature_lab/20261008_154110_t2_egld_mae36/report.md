# Feature Lab: t2_egld_mae36

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `EGLD/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__atr_change_10` | 0.01459 | 0.0147 |
| 2 | `ma_cross_context__parkinson_20` | 0.01161 | 0.0319 |
| 3 | `ma_cross_context__bb_width_20` | 0.01121 | 0.0109 |
| 4 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00957 | 0.0212 |
| 5 | `ma_cross_context__pos_in_m1` | 0.00929 | 0.0265 |
| 6 | `ma_cross_context__dist_high_w2` | 0.00827 | 0.0375 |
| 7 | `ma_geometry__bar_range` | 0.00745 | 0.0369 |
| 8 | `ma_geometry_ext__curv_short_5` | 0.00742 | 0.0071 |
| 9 | `ma_geometry__slope_short_10` | 0.00632 | 0.0188 |
| 10 | `ma_geometry__body` | 0.00599 | 0.0041 |
| 11 | `ma_geometry__slope_short_streak` | 0.00354 | 0.0452 |
| 12 | `ma_cross_context__pos_in_w1` | 0.00343 | 0.0213 |
| 13 | `ma_geometry__dist_pct_rank_200` | 0.00312 | 0.0000 |
| 14 | `ma_cross_context__adx_14` | 0.00285 | 0.0180 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 4.58 ✅ |
| `ma_cross_context__parkinson_20` | 4.15 ✅ |
| `ma_geometry__slope_short_10` | 4.07 ✅ |
| `ma_geometry__slope_short_streak` | 3.95 ✅ |
| `ma_cross_context__pos_in_w1` | 2.94 ✅ |
| `ma_geometry_ext__curv_short_5` | 2.21 ✅ |
| `ma_geometry__body` | 2.05 ✅ |
| `ma_cross_context__dist_high_w2` | 1.89 ✅ |
| `ma_cross_context__pos_in_m1` | 1.58 ✅ |
| `ma_cross_context__atr_change_10` | 1.36 ✅ |
| `ma_cross_context__adx_14` | 1.29 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.27 ✅ |
| `ma_geometry__bar_range` | 1.25 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.19 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01459, top_mi=0.0452, max_vif=4.58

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

![joint_ma_cross_context_atr_change_10](plots/joint_ma_cross_context_atr_change_10.png)

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)
