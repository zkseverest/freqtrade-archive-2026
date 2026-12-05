# Feature Lab: pp_near_fa_mae36

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **97**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_rank_200` | 0.02647 | 0.0066 |
| 2 | `ma_cross_context__gap_low_w1_m1` | 0.00566 | 0.0311 |
| 3 | `ma_geometry__close_pos_in_bar` | 0.00466 | 0.0321 |
| 4 | `ma_geometry__dist_z_50` | 0.00356 | 0.0119 |
| 5 | `ma_cross_context__bb_width_20` | 0.00333 | 0.0105 |
| 6 | `ma_geometry__slope_long_10` | 0.00290 | 0.0076 |
| 7 | `ma_geometry__n_cross_50` | 0.00275 | 0.0320 |
| 8 | `ma_geometry_ext__dist_reg_slope_10` | 0.00255 | 0.0346 |
| 9 | `ma_geometry_ext__px_vs_xlong` | 0.00253 | 0.0437 |
| 10 | `ma_geometry__body_to_range` | 0.00236 | 0.0281 |
| 11 | `ma_cross_context__dist_low_w1` | 0.00234 | 0.0052 |
| 12 | `ma_geometry__dist_min_20` | 0.00202 | 0.0000 |
| 13 | `ma_cross_context__vol_x_adx` | 0.00200 | 0.0069 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_10` | 5.07 ⚠️ |
| `ma_geometry_ext__dist_reg_slope_10` | 4.90 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 3.77 ✅ |
| `ma_geometry__dist_min_20` | 2.69 ✅ |
| `ma_cross_context__vol_rank_200` | 2.42 ✅ |
| `ma_cross_context__dist_low_w1` | 2.36 ✅ |
| `ma_cross_context__vol_x_adx` | 2.33 ✅ |
| `ma_geometry__dist_z_50` | 2.23 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.77 ✅ |
| `ma_cross_context__bb_width_20` | 1.41 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.24 ✅ |
| `ma_geometry__n_cross_50` | 1.11 ✅ |
| `ma_geometry__body_to_range` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.02647, top_mi=0.0437, max_vif=5.07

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

![joint_ma_cross_context_gap_low_w1_m1](plots/joint_ma_cross_context_gap_low_w1_m1.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)
