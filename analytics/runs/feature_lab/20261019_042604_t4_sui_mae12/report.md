# Feature Lab: t4_sui_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `SUI/USDT:USDT` | **TF:** `2h` | **Range:** `20240101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_high_w1` | 0.03446 | 0.0037 |
| 2 | `ma_cross_context__bb_width_20` | 0.03203 | 0.0825 |
| 3 | `ma_cross_context__parkinson_20` | 0.03013 | 0.0106 |
| 4 | `ma_cross_context__vol_rank_200` | 0.02541 | 0.0628 |
| 5 | `ma_geometry__lower_wick` | 0.01812 | 0.0487 |
| 6 | `ma_cross_context__adx_rank_200` | 0.01646 | 0.0629 |
| 7 | `ma_cross_context__cusum_last_sign_s` | 0.01468 | 0.0136 |
| 8 | `ma_geometry__upper_wick` | 0.00728 | 0.0018 |
| 9 | `ma_cross_context__adx_slope_5` | 0.00530 | 0.0183 |
| 10 | `ma_geometry__efficiency_20` | 0.00476 | 0.0000 |
| 11 | `ma_cross_context__atr_change_10` | 0.00296 | 0.0410 |
| 12 | `ma_geometry__slope_long_r2_20` | 0.00286 | 0.0185 |
| 13 | `ma_cross_context__expansion_age` | 0.00261 | 0.0246 |
| 14 | `ma_geometry__dist_max_20` | 0.00261 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 3.31 ✅ |
| `ma_cross_context__parkinson_20` | 3.15 ✅ |
| `ma_cross_context__vol_rank_200` | 2.16 ✅ |
| `ma_cross_context__dist_high_w1` | 1.74 ✅ |
| `ma_geometry__dist_max_20` | 1.61 ✅ |
| `ma_cross_context__atr_change_10` | 1.49 ✅ |
| `ma_cross_context__adx_rank_200` | 1.42 ✅ |
| `ma_cross_context__expansion_age` | 1.38 ✅ |
| `ma_geometry__efficiency_20` | 1.28 ✅ |
| `ma_geometry__lower_wick` | 1.26 ✅ |
| `ma_cross_context__adx_slope_5` | 1.25 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.15 ✅ |
| `ma_cross_context__cusum_last_sign_s` | 1.13 ✅ |
| `ma_geometry__upper_wick` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03446, top_mi=0.0825, max_vif=3.31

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_dist_high_w1](plots/joint_ma_cross_context_dist_high_w1.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)
