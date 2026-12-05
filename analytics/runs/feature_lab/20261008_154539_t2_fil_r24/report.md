# Feature Lab: t2_fil_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `FIL/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__body_to_range` | 0.01849 | 0.0386 |
| 2 | `ma_cross_context__atr_change_10` | 0.01118 | 0.0566 |
| 3 | `ma_geometry__dist_std_20` | 0.01016 | 0.0072 |
| 4 | `ma_geometry__lower_wick` | 0.00866 | 0.0006 |
| 5 | `ma_cross_context__adx_slope_5` | 0.00780 | 0.0117 |
| 6 | `ma_cross_context__bb_width_rank_200` | 0.00630 | 0.0228 |
| 7 | `ma_cross_context__pos_in_m1` | 0.00480 | 0.0104 |
| 8 | `ma_geometry__bar_range` | 0.00280 | 0.0475 |
| 9 | `ma_cross_context__dist_high_w2` | 0.00270 | 0.0438 |
| 10 | `ma_cross_context__gap_high_w1_m1` | 0.00223 | 0.0242 |
| 11 | `ma_cross_context__cusum_bars_since_s` | 0.00216 | 0.0612 |
| 12 | `ma_geometry__close_pos_in_bar` | 0.00194 | 0.0203 |
| 13 | `ma_cross_context__dist_high_w1` | 0.00168 | 0.0099 |
| 14 | `ma_geometry__dist_z_50` | 0.00167 | 0.0009 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_m1` | 3.21 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 3.19 ✅ |
| `ma_geometry__bar_range` | 2.63 ✅ |
| `ma_cross_context__dist_high_w1` | 2.63 ✅ |
| `ma_geometry__lower_wick` | 2.54 ✅ |
| `ma_cross_context__dist_high_w2` | 2.44 ✅ |
| `ma_geometry__dist_std_20` | 2.16 ✅ |
| `ma_geometry__dist_z_50` | 2.03 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.03 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.83 ✅ |
| `ma_geometry__body_to_range` | 1.70 ✅ |
| `ma_cross_context__atr_change_10` | 1.59 ✅ |
| `ma_cross_context__adx_slope_5` | 1.38 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.29 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01849, top_mi=0.0612, max_vif=3.21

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

![joint_ma_cross_context_atr_change_10](plots/joint_ma_cross_context_atr_change_10.png)

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)
