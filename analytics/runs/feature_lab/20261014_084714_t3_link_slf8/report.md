# Feature Lab: t3_link_slf8

**Target:** `ma_cross_stop_survival` {'horizon': 8, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 3.0, 'short': 10, 'long': 40, 'kind': 'sma'}
**Pair:** `LINK/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **92**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__dist_std_20` | 0.01964 | 0.0036 |
| 2 | `ma_geometry__slope_long_20` | 0.01561 | 0.0043 |
| 3 | `ma_cross_context__bars_since_high_w1` | 0.01364 | 0.0156 |
| 4 | `ma_cross_context__atr_ratio_7_28` | 0.01103 | 0.0055 |
| 5 | `ma_cross_context__cusum_bars_since_s` | 0.00958 | 0.0067 |
| 6 | `ma_cross_context__vol_rank_200` | 0.00933 | 0.0284 |
| 7 | `ma_geometry__lower_wick` | 0.00909 | 0.0038 |
| 8 | `ma_geometry_ext__dist_reg_r2_10` | 0.00679 | 0.0072 |
| 9 | `ma_cross_context__adx_slope_5` | 0.00568 | 0.0135 |
| 10 | `ma_geometry__n_cross_100` | 0.00541 | 0.0017 |
| 11 | `ma_geometry__bar_above_long` | 0.00536 | 0.0000 |
| 12 | `ma_cross_context__range_w1` | 0.00423 | 0.0140 |
| 13 | `ma_geometry__efficiency_20` | 0.00413 | 0.0163 |
| 14 | `ma_geometry__bar_range` | 0.00347 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__range_w1` | 2.58 ✅ |
| `ma_geometry__dist_std_20` | 2.51 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.68 ✅ |
| `ma_geometry__slope_long_20` | 1.68 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.62 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.56 ✅ |
| `ma_geometry__bar_range` | 1.53 ✅ |
| `ma_cross_context__vol_rank_200` | 1.48 ✅ |
| `ma_geometry__efficiency_20` | 1.43 ✅ |
| `ma_cross_context__adx_slope_5` | 1.40 ✅ |
| `ma_geometry__bar_above_long` | 1.35 ✅ |
| `ma_geometry__lower_wick` | 1.33 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.28 ✅ |
| `ma_geometry__n_cross_100` | 1.15 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01964, top_mi=0.0284, max_vif=2.58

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

![joint_ma_cross_context_bars_since_high_w1](plots/joint_ma_cross_context_bars_since_high_w1.png)

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)

![joint_ma_geometry_slope_long_20](plots/joint_ma_geometry_slope_long_20.png)
