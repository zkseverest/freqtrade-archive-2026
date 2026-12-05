# Feature Lab: t3_bnb_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `BNB/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__body` | 0.01653 | 0.0032 |
| 2 | `ma_cross_context__pos_in_w2` | 0.00845 | 0.0204 |
| 3 | `ma_geometry__n_cross_50` | 0.00441 | 0.0159 |
| 4 | `ma_cross_context__dist_high_w2` | 0.00419 | 0.0012 |
| 5 | `ma_cross_context__dist_low_w1` | 0.00395 | 0.0350 |
| 6 | `ma_geometry_ext__bars_to_cross_est` | 0.00381 | 0.0033 |
| 7 | `ma_cross_context__vol_x_adx` | 0.00324 | 0.0740 |
| 8 | `ma_geometry__n_cross_100` | 0.00310 | 0.0114 |
| 9 | `ma_cross_context__range_m1_over_w1` | 0.00272 | 0.0109 |
| 10 | `ma_geometry__close_pos_in_bar` | 0.00196 | 0.0129 |
| 11 | `ma_geometry_ext__ribbon_order` | 0.00158 | 0.0024 |
| 12 | `ma_geometry__dist_pct` | 0.00135 | 0.0137 |
| 13 | `ma_cross_context__cusum_bars_since_f` | 0.00119 | 0.0193 |
| 14 | `ma_geometry__efficiency_20` | 0.00082 | 0.0196 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w2` | 3.81 ✅ |
| `ma_geometry__body` | 3.33 ✅ |
| `ma_cross_context__dist_high_w2` | 2.98 ✅ |
| `ma_cross_context__dist_low_w1` | 2.64 ✅ |
| `ma_geometry__n_cross_50` | 2.50 ✅ |
| `ma_geometry__n_cross_100` | 2.27 ✅ |
| `ma_geometry__close_pos_in_bar` | 2.17 ✅ |
| `ma_geometry_ext__ribbon_order` | 2.09 ✅ |
| `ma_geometry__dist_pct` | 1.92 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.55 ✅ |
| `ma_cross_context__vol_x_adx` | 1.32 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.21 ✅ |
| `ma_geometry__efficiency_20` | 1.20 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01653, top_mi=0.0740, max_vif=3.81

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

![joint_ma_cross_context_pos_in_w2](plots/joint_ma_cross_context_pos_in_w2.png)

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)

![joint_ma_geometry_n_cross_50](plots/joint_ma_geometry_n_cross_50.png)
