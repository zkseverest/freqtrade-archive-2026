# Feature Lab: t2_enj_slf18

**Target:** `ma_cross_stop_survival` {'horizon': 18, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 10, 'long': 50, 'kind': 'sma'}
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
| 1 | `ma_geometry__slope_long_3` | 0.03973 | 0.0266 |
| 2 | `ma_geometry_ext__short_vs_mid` | 0.02162 | 0.0150 |
| 3 | `ma_geometry_ext__curv_long_10` | 0.02148 | 0.0091 |
| 4 | `ma_geometry__slope_long_20` | 0.01322 | 0.0176 |
| 5 | `ma_cross_context__bb_width_rank_200` | 0.01130 | 0.0343 |
| 6 | `ma_geometry__efficiency_20` | 0.01028 | 0.0014 |
| 7 | `ma_geometry__dist` | 0.00740 | 0.0159 |
| 8 | `ma_cross_context__range_w1` | 0.00706 | 0.0240 |
| 9 | `ma_geometry__dist_pct_rank_200` | 0.00555 | 0.0119 |
| 10 | `ma_cross_context__cusum_flips_96` | 0.00459 | 0.0290 |
| 11 | `ma_geometry__slope_short_streak` | 0.00399 | 0.0000 |
| 12 | `ma_geometry_ext__ribbon_width` | 0.00389 | 0.0174 |
| 13 | `ma_geometry_ext__bars_to_cross_est` | 0.00346 | 0.0029 |
| 14 | `ma_geometry__body_to_range` | 0.00259 | 0.0057 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_20` | 8.63 ⚠️ |
| `ma_geometry__slope_long_3` | 5.26 ⚠️ |
| `ma_geometry_ext__short_vs_mid` | 4.37 ✅ |
| `ma_geometry__slope_short_streak` | 3.50 ✅ |
| `ma_geometry_ext__curv_long_10` | 3.48 ✅ |
| `ma_geometry__dist` | 2.35 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.54 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.48 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.39 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.32 ✅ |
| `ma_cross_context__range_w1` | 1.30 ✅ |
| `ma_geometry__efficiency_20` | 1.28 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.06 ✅ |
| `ma_geometry__body_to_range` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03973, top_mi=0.0343, max_vif=8.63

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

![joint_ma_geometry_ext_curv_long_10](plots/joint_ma_geometry_ext_curv_long_10.png)

![joint_ma_geometry_ext_short_vs_mid](plots/joint_ma_geometry_ext_short_vs_mid.png)

![joint_ma_geometry_slope_long_3](plots/joint_ma_geometry_slope_long_3.png)
