# Feature Lab: t3_xmr_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `XMR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **95**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_low_w2` | 0.01170 | 0.0374 |
| 2 | `ma_geometry__bar_range` | 0.01058 | 0.0222 |
| 3 | `ma_cross_context__bb_width_20` | 0.01027 | 0.0364 |
| 4 | `ma_geometry__slope_long_r2_20` | 0.00740 | 0.0375 |
| 5 | `ma_cross_context__bb_width_rank_200` | 0.00651 | 0.0329 |
| 6 | `ma_cross_context__dist_low_m1` | 0.00609 | 0.0132 |
| 7 | `ma_geometry__slope_short_r2_10` | 0.00576 | 0.0382 |
| 8 | `ma_geometry__slope_short_10` | 0.00544 | 0.0175 |
| 9 | `ma_cross_context__atr_ratio_7_28` | 0.00315 | 0.0290 |
| 10 | `ma_geometry_ext__slope_short_std_20` | 0.00308 | 0.0010 |
| 11 | `ma_geometry_ext__px_vs_mid` | 0.00267 | 0.0067 |
| 12 | `ma_cross_context__range_w1` | 0.00257 | 0.0023 |
| 13 | `ma_cross_context__di_ratio` | 0.00243 | 0.0033 |
| 14 | `ma_geometry__dist_max_20` | 0.00186 | 0.0315 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 2.66 ✅ |
| `ma_cross_context__di_ratio` | 2.46 ✅ |
| `ma_cross_context__dist_low_w2` | 2.40 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 2.18 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.14 ✅ |
| `ma_cross_context__dist_low_m1` | 2.02 ✅ |
| `ma_geometry__dist_max_20` | 1.95 ✅ |
| `ma_cross_context__bb_width_20` | 1.89 ✅ |
| `ma_cross_context__range_w1` | 1.66 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.54 ✅ |
| `ma_geometry__slope_short_10` | 1.25 ✅ |
| `ma_geometry__bar_range` | 1.14 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.12 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01170, top_mi=0.0382, max_vif=2.66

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

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)
