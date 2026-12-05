# Feature Lab: t2_enj_slf36

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `ENJ/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__pos_in_w2` | 0.01687 | 0.0221 |
| 2 | `ma_geometry__slope_long_20` | 0.01276 | 0.0260 |
| 3 | `ma_cross_context__cusum_fill_pos_f` | 0.01050 | 0.0222 |
| 4 | `ma_geometry__dist_pct_rank_200` | 0.00950 | 0.0000 |
| 5 | `ma_geometry_ext__short_vs_mid` | 0.00833 | 0.0339 |
| 6 | `ma_geometry_ext__ribbon_width` | 0.00828 | 0.0336 |
| 7 | `ma_cross_context__gap_low_w1_m1` | 0.00788 | 0.0395 |
| 8 | `ma_geometry_ext__slope_short_std_20` | 0.00622 | 0.0193 |
| 9 | `ma_geometry_ext__dist_reg_r2_10` | 0.00526 | 0.0042 |
| 10 | `ma_cross_context__dist_high_w2` | 0.00503 | 0.0014 |
| 11 | `ma_cross_context__parkinson_20` | 0.00470 | 0.0009 |
| 12 | `ma_geometry__slope_long_3` | 0.00356 | 0.0402 |
| 13 | `ma_geometry__lower_wick` | 0.00341 | 0.0054 |
| 14 | `ma_geometry__dist_lag5` | 0.00330 | 0.0324 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag5` | 6.68 ⚠️ |
| `ma_geometry_ext__short_vs_mid` | 5.44 ⚠️ |
| `ma_geometry__slope_long_20` | 4.91 ✅ |
| `ma_cross_context__dist_high_w2` | 4.69 ✅ |
| `ma_cross_context__pos_in_w2` | 3.36 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.89 ✅ |
| `ma_geometry__slope_long_3` | 2.71 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.33 ✅ |
| `ma_cross_context__parkinson_20` | 1.22 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.15 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.10 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.10 ✅ |
| `ma_geometry__lower_wick` | 1.09 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01687, top_mi=0.0402, max_vif=6.68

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

![joint_ma_cross_context_cusum_fill_pos_f](plots/joint_ma_cross_context_cusum_fill_pos_f.png)

![joint_ma_cross_context_pos_in_w2](plots/joint_ma_cross_context_pos_in_w2.png)

![joint_ma_geometry_slope_long_20](plots/joint_ma_geometry_slope_long_20.png)
