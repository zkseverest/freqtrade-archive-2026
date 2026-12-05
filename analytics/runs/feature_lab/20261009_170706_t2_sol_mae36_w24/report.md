# Feature Lab: t2_sol_mae36_w24

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 12, 'long': 48, 'kind': 'ema'}
**Pair:** `SOL/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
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
| 1 | `ma_geometry__slope_long_r2_20` | 0.06807 | 0.0478 |
| 2 | `ma_cross_context__vol_x_adx` | 0.04855 | 0.0821 |
| 3 | `ma_cross_context__vol_rank_200` | 0.01319 | 0.0000 |
| 4 | `ma_geometry__slope_short_r2_10` | 0.01143 | 0.0648 |
| 5 | `ma_cross_context__dist_low_w2` | 0.01025 | 0.0185 |
| 6 | `ma_geometry_ext__bars_since_px_cross_long` | 0.01008 | 0.0478 |
| 7 | `ma_geometry__lower_wick` | 0.00945 | 0.0403 |
| 8 | `ma_geometry__upper_wick` | 0.00813 | 0.0024 |
| 9 | `ma_geometry__dist_min_20` | 0.00740 | 0.0391 |
| 10 | `ma_geometry__slope_long_10` | 0.00623 | 0.0720 |
| 11 | `ma_cross_context__bb_width_rank_200` | 0.00536 | 0.0676 |
| 12 | `ma_cross_context__di_plus` | 0.00512 | 0.0346 |
| 13 | `ma_cross_context__dist_low_w1` | 0.00399 | 0.0026 |
| 14 | `ma_cross_context__cusum_rate_96` | 0.00392 | 0.0018 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_rank_200` | 3.85 ✅ |
| `ma_cross_context__dist_low_w1` | 3.39 ✅ |
| `ma_cross_context__bb_width_rank_200` | 3.32 ✅ |
| `ma_cross_context__di_plus` | 3.07 ✅ |
| `ma_geometry__dist_min_20` | 2.71 ✅ |
| `ma_cross_context__vol_x_adx` | 2.41 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.77 ✅ |
| `ma_geometry__slope_long_10` | 1.65 ✅ |
| `ma_cross_context__dist_low_w2` | 1.54 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.46 ✅ |
| `ma_geometry__upper_wick` | 1.38 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.30 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.18 ✅ |
| `ma_geometry__lower_wick` | 1.17 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.06807, top_mi=0.0821, max_vif=3.85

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

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
