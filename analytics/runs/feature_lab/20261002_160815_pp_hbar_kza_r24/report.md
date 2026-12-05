# Feature Lab: pp_hbar_kza_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__body_to_range` | 0.01028 | 0.0241 |
| 2 | `ma_geometry__slope_long_r2_20` | 0.00933 | 0.0161 |
| 3 | `ma_geometry__dist_lag1` | 0.00482 | 0.0293 |
| 4 | `ma_geometry_ext__curv_short_5` | 0.00358 | 0.0003 |
| 5 | `ma_geometry__lower_wick` | 0.00358 | 0.0029 |
| 6 | `ma_geometry__dist_std_20` | 0.00353 | 0.0000 |
| 7 | `ma_cross_context__dist_high_w2` | 0.00336 | 0.0375 |
| 8 | `ma_cross_context__dist_low_w2` | 0.00303 | 0.0367 |
| 9 | `ma_cross_context__squeeze_age` | 0.00266 | 0.0519 |
| 10 | `ma_geometry_ext__px_vs_mid` | 0.00215 | 0.0063 |
| 11 | `ma_geometry__upper_wick` | 0.00198 | 0.0178 |
| 12 | `ma_geometry_ext__dist_reg_slope_10` | 0.00178 | 0.0042 |
| 13 | `ma_cross_context__cusum_net_s` | 0.00162 | 0.0360 |
| 14 | `ma_geometry__slope_long_5` | 0.00113 | 0.0144 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 8.90 ⚠️ |
| `ma_geometry__dist_lag1` | 8.58 ⚠️ |
| `ma_geometry__slope_long_5` | 3.28 ✅ |
| `ma_geometry_ext__dist_reg_slope_10` | 2.44 ✅ |
| `ma_geometry_ext__curv_short_5` | 2.28 ✅ |
| `ma_cross_context__cusum_net_s` | 2.13 ✅ |
| `ma_geometry__body_to_range` | 1.45 ✅ |
| `ma_cross_context__dist_high_w2` | 1.33 ✅ |
| `ma_geometry__upper_wick` | 1.32 ✅ |
| `ma_geometry__dist_std_20` | 1.23 ✅ |
| `ma_geometry__lower_wick` | 1.22 ✅ |
| `ma_cross_context__squeeze_age` | 1.21 ✅ |
| `ma_cross_context__dist_low_w2` | 1.20 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01028, top_mi=0.0519, max_vif=8.90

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

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)

![joint_ma_geometry_dist_lag1](plots/joint_ma_geometry_dist_lag1.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
