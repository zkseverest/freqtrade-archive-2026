# Feature Lab: t2_qtum_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `QTUM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **99**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__natr_14` | 0.01822 | 0.0036 |
| 2 | `ma_geometry__dist_acc` | 0.01202 | 0.0000 |
| 3 | `ma_geometry__dist_lag1` | 0.00670 | 0.0000 |
| 4 | `ma_cross_context__dist_low_w1` | 0.00664 | 0.0060 |
| 5 | `ma_cross_context__bb_width_rank_200` | 0.00548 | 0.0021 |
| 6 | `ma_geometry_ext__slope_short_std_20` | 0.00455 | 0.0026 |
| 7 | `ma_geometry__body` | 0.00392 | 0.0098 |
| 8 | `ma_cross_context__parkinson_20` | 0.00330 | 0.0334 |
| 9 | `ma_cross_context__vol_rank_200` | 0.00329 | 0.0105 |
| 10 | `ma_cross_context__bars_since_low_w1` | 0.00324 | 0.0075 |
| 11 | `ma_geometry__dist_std_20` | 0.00321 | 0.0000 |
| 12 | `ma_cross_context__adx_14` | 0.00305 | 0.0168 |
| 13 | `ma_geometry__slope_short_10` | 0.00275 | 0.0124 |
| 14 | `ma_geometry__upper_wick` | 0.00275 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__natr_14` | 7.12 ⚠️ |
| `ma_cross_context__parkinson_20` | 6.96 ⚠️ |
| `ma_geometry_ext__slope_short_std_20` | 3.29 ✅ |
| `ma_cross_context__bb_width_rank_200` | 3.04 ✅ |
| `ma_cross_context__vol_rank_200` | 2.96 ✅ |
| `ma_geometry__body` | 2.40 ✅ |
| `ma_geometry__dist_std_20` | 2.37 ✅ |
| `ma_geometry__dist_acc` | 2.32 ✅ |
| `ma_cross_context__dist_low_w1` | 1.81 ✅ |
| `ma_geometry__dist_lag1` | 1.62 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.60 ✅ |
| `ma_cross_context__adx_14` | 1.30 ✅ |
| `ma_geometry__slope_short_10` | 1.21 ✅ |
| `ma_geometry__upper_wick` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01822, top_mi=0.0334, max_vif=7.12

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

![joint_ma_cross_context_natr_14](plots/joint_ma_cross_context_natr_14.png)

![joint_ma_geometry_dist_acc](plots/joint_ma_geometry_dist_acc.png)

![joint_ma_geometry_dist_lag1](plots/joint_ma_geometry_dist_lag1.png)
