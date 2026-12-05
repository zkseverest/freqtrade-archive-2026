# Feature Lab: pp_bch_fa_slf48

**Target:** `ma_cross_stop_survival` {'horizon': 48, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__bb_width_rank_200` | 0.01400 | 0.0015 |
| 2 | `ma_geometry__upper_wick` | 0.00975 | 0.0000 |
| 3 | `ma_geometry__dist_z_50` | 0.00917 | 0.0122 |
| 4 | `ma_geometry_ext__curv_long_10` | 0.00632 | 0.0319 |
| 5 | `ma_geometry__dist_std_20` | 0.00587 | 0.0000 |
| 6 | `ma_cross_context__pos_in_w1` | 0.00516 | 0.0076 |
| 7 | `ma_geometry__bar_range` | 0.00460 | 0.0009 |
| 8 | `ma_cross_context__cusum_bars_since_s` | 0.00396 | 0.0262 |
| 9 | `ma_geometry__dist_lag5` | 0.00383 | 0.0226 |
| 10 | `ma_geometry_ext__px_vs_mid` | 0.00357 | 0.0000 |
| 11 | `ma_cross_context__range_w1` | 0.00323 | 0.0062 |
| 12 | `ma_cross_context__bars_since_low_w1` | 0.00263 | 0.0073 |
| 13 | `ma_cross_context__parkinson_20` | 0.00261 | 0.0310 |
| 14 | `ma_geometry_ext__dist_reg_slope_10` | 0.00244 | 0.0125 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag5` | 5.26 ⚠️ |
| `ma_geometry_ext__px_vs_mid` | 4.56 ✅ |
| `ma_cross_context__pos_in_w1` | 4.39 ✅ |
| `ma_geometry_ext__curv_long_10` | 3.27 ✅ |
| `ma_geometry_ext__dist_reg_slope_10` | 2.60 ✅ |
| `ma_geometry__dist_z_50` | 2.55 ✅ |
| `ma_cross_context__bars_since_low_w1` | 2.17 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.08 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.52 ✅ |
| `ma_cross_context__parkinson_20` | 1.48 ✅ |
| `ma_cross_context__range_w1` | 1.40 ✅ |
| `ma_geometry__dist_std_20` | 1.40 ✅ |
| `ma_geometry__bar_range` | 1.40 ✅ |
| `ma_geometry__upper_wick` | 1.30 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01400, top_mi=0.0319, max_vif=5.26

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

![joint_ma_geometry_dist_z_50](plots/joint_ma_geometry_dist_z_50.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
