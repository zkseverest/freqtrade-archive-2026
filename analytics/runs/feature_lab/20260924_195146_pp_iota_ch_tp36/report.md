# Feature Lab: pp_iota_ch_tp36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 20, 'long': 100, 'kind': 'wma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__dist_lag5` | 0.02591 | 0.0509 |
| 2 | `ma_cross_context__bars_since_high_w1` | 0.01530 | 0.0306 |
| 3 | `ma_cross_context__cusum_net_f` | 0.00921 | 0.0404 |
| 4 | `ma_geometry__dist_std_20` | 0.00852 | 0.0533 |
| 5 | `ma_geometry_ext__xlong_slope_20` | 0.00573 | 0.0265 |
| 6 | `ma_cross_context__dist_high_w2` | 0.00512 | 0.0226 |
| 7 | `ma_geometry__slope_long_3` | 0.00406 | 0.0328 |
| 8 | `ma_geometry__lower_wick` | 0.00351 | 0.0088 |
| 9 | `ma_geometry_ext__atr_vs_dist` | 0.00345 | 0.0795 |
| 10 | `ma_geometry__slope_short_r2_10` | 0.00306 | 0.0410 |
| 11 | `ma_cross_context__squeeze_age` | 0.00265 | 0.0037 |
| 12 | `ma_cross_context__rvol_ratio_10_50` | 0.00229 | 0.0080 |
| 13 | `ma_cross_context__dist_low_w1` | 0.00201 | 0.0073 |
| 14 | `ma_cross_context__bb_width_20` | 0.00166 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag5` | 3.76 ✅ |
| `ma_cross_context__dist_low_w1` | 3.54 ✅ |
| `ma_geometry__slope_long_3` | 3.01 ✅ |
| `ma_cross_context__dist_high_w2` | 2.00 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 1.99 ✅ |
| `ma_geometry__dist_std_20` | 1.60 ✅ |
| `ma_cross_context__bb_width_20` | 1.54 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.53 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.30 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.27 ✅ |
| `ma_cross_context__cusum_net_f` | 1.26 ✅ |
| `ma_cross_context__squeeze_age` | 1.21 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.14 ✅ |
| `ma_geometry__lower_wick` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02591, top_mi=0.0795, max_vif=3.76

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

![joint_ma_cross_context_bars_since_high_w1](plots/joint_ma_cross_context_bars_since_high_w1.png)

![joint_ma_cross_context_cusum_net_f](plots/joint_ma_cross_context_cusum_net_f.png)

![joint_ma_geometry_dist_lag5](plots/joint_ma_geometry_dist_lag5.png)
