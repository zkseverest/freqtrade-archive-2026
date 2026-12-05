# Feature Lab: t2_arpa_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `ARPA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__px_vs_short_pct` | 0.01326 | 0.0201 |
| 2 | `ma_geometry_ext__atr_vs_dist` | 0.01014 | 0.0034 |
| 3 | `ma_cross_context__pos_in_m1` | 0.00932 | 0.0268 |
| 4 | `ma_cross_context__atr_change_10` | 0.00768 | 0.0062 |
| 5 | `ma_geometry_ext__ribbon_width` | 0.00675 | 0.0081 |
| 6 | `ma_cross_context__cusum_net_f` | 0.00567 | 0.0260 |
| 7 | `ma_geometry__prev_state_len` | 0.00544 | 0.0316 |
| 8 | `ma_geometry_ext__dist_reg_r2_10` | 0.00514 | 0.0492 |
| 9 | `ma_geometry__slope_long_5` | 0.00451 | 0.0082 |
| 10 | `ma_cross_context__di_minus` | 0.00392 | 0.0117 |
| 11 | `ma_cross_context__cusum_bars_since_s` | 0.00376 | 0.0119 |
| 12 | `ma_geometry_ext__dist_reg_slope_10` | 0.00354 | 0.0326 |
| 13 | `ma_geometry_ext__xlong_slope_20` | 0.00312 | 0.0162 |
| 14 | `ma_geometry__dist_std_20` | 0.00272 | 0.0294 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__xlong_slope_20` | 4.92 ✅ |
| `ma_geometry_ext__dist_reg_slope_10` | 4.20 ✅ |
| `ma_geometry__px_vs_short_pct` | 1.87 ✅ |
| `ma_cross_context__pos_in_m1` | 1.73 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.63 ✅ |
| `ma_geometry__dist_std_20` | 1.47 ✅ |
| `ma_cross_context__di_minus` | 1.46 ✅ |
| `ma_cross_context__atr_change_10` | 1.35 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.29 ✅ |
| `ma_geometry__slope_long_5` | 1.24 ✅ |
| `ma_geometry__prev_state_len` | 1.22 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.22 ✅ |
| `ma_cross_context__cusum_net_f` | 1.18 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01326, top_mi=0.0492, max_vif=4.92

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

![joint_ma_cross_context_pos_in_m1](plots/joint_ma_cross_context_pos_in_m1.png)

![joint_ma_geometry_ext_atr_vs_dist](plots/joint_ma_geometry_ext_atr_vs_dist.png)

![joint_ma_geometry_px_vs_short_pct](plots/joint_ma_geometry_px_vs_short_pct.png)
