# Feature Lab: pp_bch_ch_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.02756 | 0.0177 |
| 2 | `ma_cross_context__vol_rank_200` | 0.01855 | 0.0494 |
| 3 | `ma_cross_context__rvol_ratio_10_50` | 0.01001 | 0.0221 |
| 4 | `ma_cross_context__dist_low_w1` | 0.00833 | 0.0028 |
| 5 | `ma_geometry__n_cross_100` | 0.00574 | 0.0255 |
| 6 | `ma_cross_context__cusum_fill_pos_f` | 0.00415 | 0.0203 |
| 7 | `ma_cross_context__dist_low_m1` | 0.00372 | 0.0115 |
| 8 | `ma_geometry__dist_min_20` | 0.00290 | 0.0264 |
| 9 | `ma_cross_context__adx_28` | 0.00234 | 0.0133 |
| 10 | `ma_geometry_ext__ribbon_width` | 0.00150 | 0.0000 |
| 11 | `ma_cross_context__vol_x_adx` | 0.00148 | 0.0184 |
| 12 | `ma_geometry__lower_wick` | 0.00147 | 0.0111 |
| 13 | `ma_cross_context__bb_width_rank_200` | 0.00128 | 0.0051 |
| 14 | `ma_geometry__bar_above_long` | 0.00102 | 0.0083 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_x_adx` | 3.80 ✅ |
| `ma_cross_context__vol_rank_200` | 3.78 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.69 ✅ |
| `ma_cross_context__adx_28` | 1.97 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.88 ✅ |
| `ma_cross_context__parkinson_20` | 1.70 ✅ |
| `ma_cross_context__dist_low_w1` | 1.67 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.62 ✅ |
| `ma_geometry__dist_min_20` | 1.51 ✅ |
| `ma_geometry__bar_above_long` | 1.42 ✅ |
| `ma_cross_context__dist_low_m1` | 1.41 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.24 ✅ |
| `ma_geometry__lower_wick` | 1.12 ✅ |
| `ma_geometry__n_cross_100` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02756, top_mi=0.0494, max_vif=3.80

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

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
