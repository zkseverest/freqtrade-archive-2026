# Feature Lab: pp_dot_ch_mae36

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry_ext__curv_long_10` | 0.02407 | 0.0340 |
| 2 | `ma_cross_context__vol_rank_200` | 0.01968 | 0.0404 |
| 3 | `ma_geometry_ext__dist_reg_r2_10` | 0.01726 | 0.0429 |
| 4 | `ma_geometry__dist_acc` | 0.01573 | 0.0128 |
| 5 | `ma_cross_context__adx_slope_5` | 0.01385 | 0.0019 |
| 6 | `ma_cross_context__adx_14` | 0.01273 | 0.0036 |
| 7 | `ma_cross_context__vol_x_adx` | 0.01055 | 0.0517 |
| 8 | `ma_cross_context__cusum_fill_neg_f` | 0.01053 | 0.0206 |
| 9 | `ma_cross_context__cusum_net_s` | 0.00795 | 0.0208 |
| 10 | `ma_cross_context__parkinson_20` | 0.00762 | 0.0192 |
| 11 | `ma_cross_context__range_w1` | 0.00699 | 0.0394 |
| 12 | `ma_cross_context__dist_high_w2` | 0.00699 | 0.0077 |
| 13 | `ma_geometry__body_to_range` | 0.00441 | 0.0034 |
| 14 | `ma_geometry_ext__bars_to_cross_est` | 0.00423 | 0.0248 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_x_adx` | 4.14 ✅ |
| `ma_cross_context__vol_rank_200` | 2.65 ✅ |
| `ma_cross_context__adx_14` | 2.48 ✅ |
| `ma_cross_context__dist_high_w2` | 1.69 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.53 ✅ |
| `ma_cross_context__cusum_net_s` | 1.46 ✅ |
| `ma_cross_context__parkinson_20` | 1.39 ✅ |
| `ma_cross_context__range_w1` | 1.22 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.22 ✅ |
| `ma_cross_context__adx_slope_5` | 1.20 ✅ |
| `ma_geometry__dist_acc` | 1.18 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.15 ✅ |
| `ma_geometry__body_to_range` | 1.05 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02407, top_mi=0.0517, max_vif=4.14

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

![joint_ma_geometry_ext_curv_long_10](plots/joint_ma_geometry_ext_curv_long_10.png)

![joint_ma_geometry_ext_dist_reg_r2_10](plots/joint_ma_geometry_ext_dist_reg_r2_10.png)
