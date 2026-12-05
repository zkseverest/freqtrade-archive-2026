# Feature Lab: t4_op_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `OP/USDT:USDT` | **TF:** `2h` | **Range:** `20230101-20260101`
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
| 1 | `ma_geometry__upper_wick` | 0.02971 | 0.0285 |
| 2 | `ma_cross_context__dist_high_w2` | 0.02647 | 0.0028 |
| 3 | `ma_geometry_ext__short_vs_mid` | 0.01354 | 0.1033 |
| 4 | `ma_geometry__slope_long_r2_20` | 0.01270 | 0.0001 |
| 5 | `ma_geometry__lower_wick` | 0.00939 | 0.0000 |
| 6 | `ma_geometry__close_pos_in_bar` | 0.00891 | 0.0003 |
| 7 | `ma_cross_context__di_ratio` | 0.00888 | 0.0021 |
| 8 | `ma_cross_context__cusum_net_s` | 0.00833 | 0.0302 |
| 9 | `ma_geometry_ext__bars_to_cross_est` | 0.00797 | 0.0123 |
| 10 | `ma_cross_context__adx_slope_5` | 0.00649 | 0.0149 |
| 11 | `ma_geometry__prev_state_len` | 0.00584 | 0.0000 |
| 12 | `ma_geometry__dist_lag5` | 0.00512 | 0.0930 |
| 13 | `ma_cross_context__bars_since_high_w1` | 0.00413 | 0.0221 |
| 14 | `ma_geometry__bar_range` | 0.00411 | 0.0077 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__short_vs_mid` | 6.27 ⚠️ |
| `ma_geometry__dist_lag5` | 5.50 ⚠️ |
| `ma_cross_context__di_ratio` | 4.08 ✅ |
| `ma_geometry__lower_wick` | 1.92 ✅ |
| `ma_cross_context__cusum_net_s` | 1.92 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.92 ✅ |
| `ma_geometry__bar_range` | 1.59 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.48 ✅ |
| `ma_geometry__prev_state_len` | 1.46 ✅ |
| `ma_geometry__upper_wick` | 1.44 ✅ |
| `ma_cross_context__dist_high_w2` | 1.43 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.34 ✅ |
| `ma_cross_context__adx_slope_5` | 1.11 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02971, top_mi=0.1033, max_vif=6.27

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

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_geometry_ext_short_vs_mid](plots/joint_ma_geometry_ext_short_vs_mid.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
