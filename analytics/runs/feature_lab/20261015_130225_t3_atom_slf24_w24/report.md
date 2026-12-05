# Feature Lab: t3_atom_slf24_w24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 3.0, 'short': 10, 'long': 40, 'kind': 'sma'}
**Pair:** `ATOM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_rank_200` | 0.01498 | 0.0048 |
| 2 | `ma_cross_context__pos_in_w1` | 0.01092 | 0.0496 |
| 3 | `ma_cross_context__vol_rank_200` | 0.00992 | 0.0362 |
| 4 | `ma_cross_context__cusum_dir_agree` | 0.00987 | 0.0125 |
| 5 | `ma_geometry__dist_pct_rank_200` | 0.00927 | 0.0642 |
| 6 | `ma_cross_context__dist_low_w2` | 0.00872 | 0.0094 |
| 7 | `ma_cross_context__adx_slope_5` | 0.00621 | 0.0357 |
| 8 | `ma_cross_context__dist_low_w1` | 0.00615 | 0.0183 |
| 9 | `ma_geometry__dist_z_50` | 0.00528 | 0.0000 |
| 10 | `ma_geometry__dist` | 0.00451 | 0.0185 |
| 11 | `ma_cross_context__gap_high_w1_m1` | 0.00352 | 0.0310 |
| 12 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00339 | 0.0222 |
| 13 | `ma_cross_context__cusum_bars_since_s` | 0.00264 | 0.0259 |
| 14 | `ma_geometry__dist_min_20` | 0.00237 | 0.0124 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_low_w1` | 4.76 ✅ |
| `ma_cross_context__pos_in_w1` | 3.81 ✅ |
| `ma_geometry__dist_z_50` | 3.62 ✅ |
| `ma_cross_context__bb_width_rank_200` | 3.54 ✅ |
| `ma_cross_context__dist_low_w2` | 2.86 ✅ |
| `ma_geometry__dist_min_20` | 2.80 ✅ |
| `ma_cross_context__vol_rank_200` | 2.69 ✅ |
| `ma_geometry__dist` | 2.36 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.73 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.59 ✅ |
| `ma_cross_context__adx_slope_5` | 1.35 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.23 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.16 ✅ |
| `ma_cross_context__cusum_dir_agree` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01498, top_mi=0.0642, max_vif=4.76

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

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_cross_context_pos_in_w1](plots/joint_ma_cross_context_pos_in_w1.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
