# Feature Lab: pp_dot_ch_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__body` | 0.01936 | 0.0024 |
| 2 | `ma_geometry_ext__dist_reg_r2_10` | 0.01449 | 0.0013 |
| 3 | `ma_geometry__n_cross_100` | 0.01147 | 0.0304 |
| 4 | `ma_geometry__slope_long_20` | 0.00716 | 0.0005 |
| 5 | `ma_cross_context__dist_low_w2` | 0.00691 | 0.0102 |
| 6 | `ma_geometry_ext__dist_curv_10` | 0.00532 | 0.0143 |
| 7 | `ma_cross_context__cusum_net_s` | 0.00413 | 0.0047 |
| 8 | `ma_geometry__dist_lag5` | 0.00402 | 0.0000 |
| 9 | `ma_cross_context__adx_fast_slow` | 0.00319 | 0.0116 |
| 10 | `ma_cross_context__cusum_bars_since_f` | 0.00312 | 0.0077 |
| 11 | `ma_geometry_ext__curv_long_10` | 0.00277 | 0.0191 |
| 12 | `ma_geometry__dist` | 0.00220 | 0.0000 |
| 13 | `ma_cross_context__adx_14` | 0.00185 | 0.0056 |
| 14 | `ma_cross_context__squeeze_age` | 0.00160 | 0.0395 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag5` | 5.20 ⚠️ |
| `ma_geometry__slope_long_20` | 4.29 ✅ |
| `ma_geometry_ext__dist_curv_10` | 3.65 ✅ |
| `ma_geometry__dist` | 3.30 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.86 ✅ |
| `ma_cross_context__cusum_net_s` | 1.53 ✅ |
| `ma_geometry__body` | 1.45 ✅ |
| `ma_cross_context__dist_low_w2` | 1.44 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.37 ✅ |
| `ma_cross_context__adx_14` | 1.25 ✅ |
| `ma_geometry__n_cross_100` | 1.22 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.18 ✅ |
| `ma_cross_context__squeeze_age` | 1.13 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01936, top_mi=0.0395, max_vif=5.20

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

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)

![joint_ma_geometry_ext_dist_reg_r2_10](plots/joint_ma_geometry_ext_dist_reg_r2_10.png)

![joint_ma_geometry_n_cross_100](plots/joint_ma_geometry_n_cross_100.png)
