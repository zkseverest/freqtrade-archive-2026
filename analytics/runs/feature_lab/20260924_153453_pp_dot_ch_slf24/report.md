# Feature Lab: pp_dot_ch_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **92**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__pos_in_w2` | 0.01303 | 0.0078 |
| 2 | `ma_cross_context__dist_low_m1` | 0.01226 | 0.0166 |
| 3 | `ma_geometry__slope_short_r2_10` | 0.00806 | 0.0000 |
| 4 | `ma_cross_context__vol_rank_200` | 0.00706 | 0.0142 |
| 5 | `ma_geometry_ext__curv_short_5` | 0.00616 | 0.0122 |
| 6 | `ma_cross_context__bb_width_rank_200` | 0.00589 | 0.0172 |
| 7 | `ma_cross_context__vol_x_adx` | 0.00363 | 0.0055 |
| 8 | `ma_cross_context__cusum_fill_pos_f` | 0.00276 | 0.0450 |
| 9 | `ma_geometry__dist_pct_rank_200` | 0.00249 | 0.0000 |
| 10 | `ma_geometry__dist_min_20` | 0.00221 | 0.0000 |
| 11 | `ma_geometry__dist_lag5` | 0.00215 | 0.0000 |
| 12 | `ma_cross_context__cusum_fill_pos_s` | 0.00198 | 0.0606 |
| 13 | `ma_cross_context__cusum_fill_neg_f` | 0.00194 | 0.0123 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag5` | 5.65 ⚠️ |
| `ma_geometry__dist_min_20` | 3.55 ✅ |
| `ma_geometry_ext__curv_short_5` | 3.09 ✅ |
| `ma_cross_context__vol_rank_200` | 2.83 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.63 ✅ |
| `ma_cross_context__vol_x_adx` | 2.37 ✅ |
| `ma_cross_context__pos_in_w2` | 2.00 ✅ |
| `ma_cross_context__dist_low_m1` | 1.60 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.45 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.28 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.23 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.17 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01303, top_mi=0.0606, max_vif=5.65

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

![joint_ma_cross_context_dist_low_m1](plots/joint_ma_cross_context_dist_low_m1.png)

![joint_ma_cross_context_pos_in_w2](plots/joint_ma_cross_context_pos_in_w2.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
