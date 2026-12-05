# Feature Lab: t2_qtum_mae8_w24

**Target:** `ma_cross_quality` {'horizon': 8, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `QTUM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.07426 | 0.0471 |
| 2 | `ma_cross_context__pos_in_w1` | 0.02036 | 0.0199 |
| 3 | `ma_geometry__dist_pct_rank_200` | 0.01967 | 0.0460 |
| 4 | `ma_cross_context__atr_change_10` | 0.01646 | 0.0067 |
| 5 | `ma_cross_context__bb_width_20` | 0.01570 | 0.0557 |
| 6 | `ma_geometry__body` | 0.01063 | 0.0000 |
| 7 | `ma_geometry__dist_acc` | 0.00982 | 0.0092 |
| 8 | `ma_geometry__dist_lag5` | 0.00725 | 0.0407 |
| 9 | `ma_cross_context__dist_low_m1` | 0.00704 | 0.0393 |
| 10 | `ma_cross_context__di_minus` | 0.00642 | 0.0332 |
| 11 | `ma_geometry__close_pos_in_bar` | 0.00590 | 0.0075 |
| 12 | `ma_geometry_ext__xlong_slope_20` | 0.00584 | 0.0045 |
| 13 | `ma_cross_context__pos_in_m1` | 0.00476 | 0.0383 |
| 14 | `ma_cross_context__vol_x_adx` | 0.00440 | 0.0219 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__body` | 4.22 ✅ |
| `ma_cross_context__bb_width_20` | 3.85 ✅ |
| `ma_cross_context__parkinson_20` | 3.75 ✅ |
| `ma_cross_context__pos_in_m1` | 2.79 ✅ |
| `ma_cross_context__pos_in_w1` | 2.44 ✅ |
| `ma_geometry__dist_acc` | 2.29 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 2.29 ✅ |
| `ma_cross_context__di_minus` | 2.18 ✅ |
| `ma_geometry__close_pos_in_bar` | 2.17 ✅ |
| `ma_cross_context__dist_low_m1` | 2.16 ✅ |
| `ma_cross_context__vol_x_adx` | 1.57 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.26 ✅ |
| `ma_cross_context__atr_change_10` | 1.24 ✅ |
| `ma_geometry__dist_lag5` | 1.19 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.07426, top_mi=0.0557, max_vif=4.22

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_pos_in_w1](plots/joint_ma_cross_context_pos_in_w1.png)

![joint_ma_geometry_dist_pct_rank_200](plots/joint_ma_geometry_dist_pct_rank_200.png)
