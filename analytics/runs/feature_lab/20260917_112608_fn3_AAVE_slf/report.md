# Feature Lab: fn3_AAVE_slf

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'sl_first', 'short': 10, 'long': 50, 'kind': 'wma', 'tp_mult': 4.0}
**Pair:** `AAVE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **92**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_low_w2` | 0.01915 | 0.0108 |
| 2 | `ma_geometry__lower_wick` | 0.00900 | 0.0035 |
| 3 | `ma_geometry__slope_long_5` | 0.00415 | 0.0139 |
| 4 | `ma_cross_context__dist_low_m1` | 0.00380 | 0.0045 |
| 5 | `ma_cross_context__bb_width_rank_200` | 0.00326 | 0.0108 |
| 6 | `ma_cross_context__di_minus` | 0.00292 | 0.0276 |
| 7 | `ma_geometry__approach_gap` | 0.00268 | 0.0293 |
| 8 | `ma_cross_context__bars_since_high_w1` | 0.00247 | 0.0052 |
| 9 | `ma_cross_context__dist_low_w1` | 0.00246 | 0.0170 |
| 10 | `ma_geometry_ext__bars_to_cross_est` | 0.00223 | 0.0263 |
| 11 | `ma_geometry_ext__ribbon_width` | 0.00193 | 0.0092 |
| 12 | `ma_cross_context__cusum_last_sign_f` | 0.00172 | 0.0139 |
| 13 | `ma_cross_context__di_plus` | 0.00158 | 0.0421 |
| 14 | `ma_cross_context__cusum_net_s` | 0.00145 | 0.0062 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_last_sign_f` | 3.20 ✅ |
| `ma_cross_context__dist_low_w2` | 2.62 ✅ |
| `ma_cross_context__di_plus` | 2.51 ✅ |
| `ma_cross_context__di_minus` | 2.41 ✅ |
| `ma_geometry__approach_gap` | 2.30 ✅ |
| `ma_cross_context__cusum_net_s` | 2.23 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 2.03 ✅ |
| `ma_cross_context__dist_low_w1` | 2.01 ✅ |
| `ma_cross_context__dist_low_m1` | 1.84 ✅ |
| `ma_geometry__slope_long_5` | 1.77 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.64 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.60 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.55 ✅ |
| `ma_geometry__lower_wick` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01915, top_mi=0.0421, max_vif=3.20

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

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)

![joint_ma_geometry_slope_long_5](plots/joint_ma_geometry_slope_long_5.png)
