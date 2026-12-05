# Feature Lab: zec2h_e520_tp

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mfe', 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `ZEC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **21**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.01530 | 0.0038 |
| 2 | `ma_cross_context__rvol_ratio_10_50` | 0.01249 | 0.0500 |
| 3 | `ma_cross_context__vol_rank_200` | 0.00933 | 0.0385 |
| 4 | `ma_geometry_ext__ribbon_width` | 0.00764 | 0.0203 |
| 5 | `ma_cross_context__squeeze_age` | 0.00404 | 0.0211 |
| 6 | `ma_cross_context__cusum_net_s` | 0.00351 | 0.0217 |
| 7 | `ma_cross_context__bb_width_20` | 0.00341 | 0.0531 |
| 8 | `ma_cross_context__di_minus` | 0.00316 | 0.0303 |
| 9 | `ma_geometry__px_vs_long_pct` | 0.00292 | 0.0020 |
| 10 | `ma_geometry_ext__ribbon_order` | 0.00160 | 0.0173 |
| 11 | `ma_geometry__dist_lag5` | 0.00133 | 0.0000 |
| 12 | `ma_geometry__dist_std_20` | 0.00127 | 0.0000 |
| 13 | `ma_geometry_ext__curv_long_10` | 0.00102 | 0.0081 |
| 14 | `ma_cross_context__adx_14` | 0.00089 | 0.0039 |
| 15 | `ma_cross_context__expansion_age` | 0.00075 | 0.0005 |
| 16 | `ma_geometry__dist_z_50` | 0.00036 | 0.0000 |
| 17 | `ma_geometry_ext__px_above_short_frac_20` | 0.00026 | 0.0112 |
| 18 | `ma_geometry_ext__atr_vs_dist` | 0.00015 | 0.0011 |
| 19 | `ma_cross_context__dist_high_w1` | 0.00010 | 0.0175 |
| 20 | `ma_cross_context__adx_change_1` | 0.00001 | 0.0599 |
| 21 | `ma_geometry__n_cross_50` | 0.00000 | 0.0040 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 6.90 ⚠️ |
| `ma_cross_context__parkinson_20` | 5.84 ⚠️ |
| `ma_geometry__px_vs_long_pct` | 2.89 ✅ |
| `ma_cross_context__dist_high_w1` | 2.71 ✅ |
| `ma_geometry__dist_lag5` | 2.67 ✅ |
| `ma_cross_context__adx_14` | 2.59 ✅ |
| `ma_geometry__dist_z_50` | 2.54 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.52 ✅ |
| `ma_geometry_ext__ribbon_order` | 2.39 ✅ |
| `ma_geometry__dist_std_20` | 2.21 ✅ |
| `ma_cross_context__cusum_net_s` | 2.17 ✅ |
| `ma_cross_context__vol_rank_200` | 2.06 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.96 ✅ |
| `ma_cross_context__adx_change_1` | 1.91 ✅ |
| `ma_cross_context__di_minus` | 1.83 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.62 ✅ |
| `ma_cross_context__squeeze_age` | 1.52 ✅ |
| `ma_cross_context__expansion_age` | 1.50 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.44 ✅ |
| `ma_geometry__n_cross_50` | 1.26 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.24 ✅ |

## Decision

**MODEL_LAB** — final=21, top_perm=0.01530, top_mi=0.0599, max_vif=6.90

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
