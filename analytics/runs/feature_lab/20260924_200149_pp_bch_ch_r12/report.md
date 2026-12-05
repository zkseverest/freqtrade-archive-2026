# Feature Lab: pp_bch_ch_r12

**Target:** `ma_cross_outcome` {'horizon': 12, 'sl_mult': 2.5, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_geometry__slope_short_r2_10` | 0.01217 | 0.0323 |
| 2 | `ma_cross_context__cusum_fill_pos_s` | 0.01096 | 0.0068 |
| 3 | `ma_geometry_ext__dist_reg_slope_10` | 0.00756 | 0.0275 |
| 4 | `ma_geometry__dist_pct` | 0.00526 | 0.0449 |
| 5 | `ma_geometry_ext__ribbon_width` | 0.00454 | 0.0049 |
| 6 | `ma_cross_context__cusum_bars_since_s` | 0.00352 | 0.0276 |
| 7 | `ma_cross_context__atr_ratio_7_28` | 0.00329 | 0.0096 |
| 8 | `ma_geometry_ext__px_vs_mid` | 0.00205 | 0.0180 |
| 9 | `ma_cross_context__break_w1_x_dir` | 0.00184 | 0.0021 |
| 10 | `ma_geometry__n_cross_100` | 0.00140 | 0.0010 |
| 11 | `ma_cross_context__adx_rank_200` | 0.00133 | 0.0218 |
| 12 | `ma_cross_context__parkinson_20` | 0.00114 | 0.2787 |
| 13 | `ma_geometry__lower_wick` | 0.00110 | 0.0009 |
| 14 | `ma_cross_context__cusum_flips_96` | 0.00084 | 0.0065 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 3.39 ✅ |
| `ma_geometry__dist_pct` | 2.71 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.87 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.72 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.55 ✅ |
| `ma_cross_context__adx_rank_200` | 1.49 ✅ |
| `ma_cross_context__parkinson_20` | 1.25 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.24 ✅ |
| `ma_geometry_ext__dist_reg_slope_10` | 1.22 ✅ |
| `ma_cross_context__break_w1_x_dir` | 1.17 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.16 ✅ |
| `ma_geometry__lower_wick` | 1.12 ✅ |
| `ma_geometry__n_cross_100` | 1.11 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01217, top_mi=0.2787, max_vif=3.39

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

![joint_ma_cross_context_cusum_fill_pos_s](plots/joint_ma_cross_context_cusum_fill_pos_s.png)

![joint_ma_geometry_ext_dist_reg_slope_10](plots/joint_ma_geometry_ext_dist_reg_slope_10.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
