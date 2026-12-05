# Feature Lab: pp_iota_fa_tp12

**Target:** `ma_cross_outcome` {'horizon': 12, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__pos_in_w2` | 0.01211 | 0.0088 |
| 2 | `ma_geometry__lower_wick` | 0.00711 | 0.0000 |
| 3 | `ma_geometry__body_to_range` | 0.00577 | 0.0244 |
| 4 | `ma_cross_context__adx_change_1` | 0.00544 | 0.0024 |
| 5 | `ma_cross_context__cusum_fill_pos_s` | 0.00501 | 0.0105 |
| 6 | `ma_geometry_ext__curv_long_10` | 0.00427 | 0.0061 |
| 7 | `ma_cross_context__bb_width_20` | 0.00386 | 0.0114 |
| 8 | `ma_geometry_ext__ribbon_width` | 0.00355 | 0.0000 |
| 9 | `ma_geometry__bar_above_long` | 0.00313 | 0.0000 |
| 10 | `ma_geometry__dist` | 0.00298 | 0.0000 |
| 11 | `ma_cross_context__gap_low_w1_m1` | 0.00260 | 0.0165 |
| 12 | `ma_geometry__dist_z_50` | 0.00251 | 0.0113 |
| 13 | `ma_geometry__n_cross_50` | 0.00216 | 0.0000 |
| 14 | `ma_geometry__dist_std_20` | 0.00206 | 0.0149 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_z_50` | 3.22 ✅ |
| `ma_geometry__bar_above_long` | 3.17 ✅ |
| `ma_geometry__dist` | 3.05 ✅ |
| `ma_cross_context__pos_in_w2` | 2.58 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.87 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.73 ✅ |
| `ma_geometry__dist_std_20` | 1.70 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.44 ✅ |
| `ma_cross_context__adx_change_1` | 1.37 ✅ |
| `ma_geometry__lower_wick` | 1.33 ✅ |
| `ma_geometry__body_to_range` | 1.21 ✅ |
| `ma_cross_context__bb_width_20` | 1.18 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.16 ✅ |
| `ma_geometry__n_cross_50` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01211, top_mi=0.0244, max_vif=3.22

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

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
