# Feature Lab: t4_op_tp36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `OP/USDT:USDT` | **TF:** `2h` | **Range:** `20230101-20260101`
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
| 1 | `ma_cross_context__di_minus` | 0.01260 | 0.0211 |
| 2 | `ma_cross_context__di_ratio` | 0.00851 | 0.0320 |
| 3 | `ma_geometry_ext__bars_to_cross_est` | 0.00837 | 0.0000 |
| 4 | `ma_geometry__upper_wick` | 0.00763 | 0.0000 |
| 5 | `ma_cross_context__adx_slope_5` | 0.00543 | 0.0291 |
| 6 | `ma_geometry__dist_min_20` | 0.00434 | 0.0000 |
| 7 | `ma_geometry__dist_pct_rank_200` | 0.00350 | 0.0071 |
| 8 | `ma_geometry__close_pos_in_bar` | 0.00337 | 0.0000 |
| 9 | `ma_cross_context__cusum_last_sign_s` | 0.00122 | 0.0439 |
| 10 | `ma_cross_context__bb_width_rank_200` | 0.00107 | 0.0000 |
| 11 | `ma_cross_context__dist_low_w2` | 0.00062 | 0.0097 |
| 12 | `ma_cross_context__parkinson_20` | 0.00054 | 0.0082 |
| 13 | `ma_geometry_ext__ribbon_order` | 0.00046 | 0.0096 |
| 14 | `ma_geometry__body_to_range` | 0.00028 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__di_ratio` | 6.87 ⚠️ |
| `ma_cross_context__di_minus` | 6.06 ⚠️ |
| `ma_geometry__dist_min_20` | 2.01 ✅ |
| `ma_geometry_ext__ribbon_order` | 1.84 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.84 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.79 ✅ |
| `ma_geometry__upper_wick` | 1.75 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.50 ✅ |
| `ma_cross_context__parkinson_20` | 1.49 ✅ |
| `ma_cross_context__dist_low_w2` | 1.40 ✅ |
| `ma_geometry__body_to_range` | 1.39 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.28 ✅ |
| `ma_cross_context__adx_slope_5` | 1.21 ✅ |
| `ma_cross_context__cusum_last_sign_s` | 1.15 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01260, top_mi=0.0439, max_vif=6.87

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

![joint_ma_cross_context_di_minus](plots/joint_ma_cross_context_di_minus.png)

![joint_ma_cross_context_di_ratio](plots/joint_ma_cross_context_di_ratio.png)

![joint_ma_geometry_ext_bars_to_cross_est](plots/joint_ma_geometry_ext_bars_to_cross_est.png)
