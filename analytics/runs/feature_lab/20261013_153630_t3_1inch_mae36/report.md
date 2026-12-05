# Feature Lab: t3_1inch_mae36

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `1INCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.03561 | 0.0102 |
| 2 | `ma_cross_context__pos_in_m1` | 0.01241 | 0.0400 |
| 3 | `ma_cross_context__adx_change_1` | 0.01067 | 0.0294 |
| 4 | `ma_geometry__bar_range` | 0.00994 | 0.0000 |
| 5 | `ma_cross_context__vol_rank_200` | 0.00974 | 0.0063 |
| 6 | `ma_geometry__dist_pct` | 0.00891 | 0.0000 |
| 7 | `ma_geometry__body` | 0.00825 | 0.0187 |
| 8 | `ma_geometry__slope_short_r2_10` | 0.00722 | 0.0049 |
| 9 | `ma_geometry__dist_lag5` | 0.00478 | 0.0000 |
| 10 | `ma_geometry__dist_pct_rank_200` | 0.00461 | 0.0360 |
| 11 | `ma_cross_context__cusum_flips_96` | 0.00410 | 0.0332 |
| 12 | `ma_cross_context__vol_x_adx` | 0.00393 | 0.0080 |
| 13 | `ma_cross_context__cusum_rate_96` | 0.00349 | 0.0115 |
| 14 | `ma_geometry_ext__slope_rank_short_100` | 0.00336 | 0.0375 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__slope_rank_short_100` | 6.65 ⚠️ |
| `ma_geometry__dist_lag5` | 4.42 ✅ |
| `ma_geometry__dist_pct` | 2.85 ✅ |
| `ma_cross_context__vol_rank_200` | 2.61 ✅ |
| `ma_cross_context__cusum_rate_96` | 2.36 ✅ |
| `ma_cross_context__cusum_flips_96` | 2.17 ✅ |
| `ma_cross_context__vol_x_adx` | 2.12 ✅ |
| `ma_geometry__body` | 1.99 ✅ |
| `ma_cross_context__adx_change_1` | 1.53 ✅ |
| `ma_cross_context__parkinson_20` | 1.51 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.46 ✅ |
| `ma_geometry__bar_range` | 1.40 ✅ |
| `ma_cross_context__pos_in_m1` | 1.33 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.16 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03561, top_mi=0.0400, max_vif=6.65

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

![joint_ma_cross_context_adx_change_1](plots/joint_ma_cross_context_adx_change_1.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_pos_in_m1](plots/joint_ma_cross_context_pos_in_m1.png)
