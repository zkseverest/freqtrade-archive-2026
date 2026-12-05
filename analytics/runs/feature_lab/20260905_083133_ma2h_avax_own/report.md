# Feature Lab: ma2h_avax_own

**Target:** `ma_cross_outcome` {'horizon': 96, 'sl_mult': 2.0, 'tp_mult': 6.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `AVAX/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **87**
- After MI top-N: **60**
- After permutation importance: **18**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__natr_14` | 0.00952 | 0.4219 |
| 2 | `ma_geometry__dist_z_50` | 0.00700 | 0.0705 |
| 3 | `ma_geometry_ext__slope_short_std_20` | 0.00455 | 0.0118 |
| 4 | `ma_cross_context__bb_width_rank_200` | 0.00443 | 0.0101 |
| 5 | `ma_geometry__lower_wick` | 0.00429 | 0.0002 |
| 6 | `ma_geometry__slope_long_r2_20` | 0.00388 | 0.0000 |
| 7 | `ma_geometry_ext__dist_curv_10` | 0.00277 | 0.0101 |
| 8 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00248 | 0.0439 |
| 9 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00241 | 0.0259 |
| 10 | `ma_cross_context__atr_change_10` | 0.00177 | 0.0335 |
| 11 | `ma_geometry__dist_pct` | 0.00172 | 0.0498 |
| 12 | `ma_cross_context__adx_change_1` | 0.00162 | 0.0011 |
| 13 | `ma_cross_context__atr_ratio_7_28` | 0.00148 | 0.0014 |
| 14 | `ma_geometry__efficiency_20` | 0.00057 | 0.0228 |
| 15 | `ma_geometry__slope_short_streak` | 0.00045 | 0.0000 |
| 16 | `ma_cross_context__gap_low_w1_m1` | 0.00043 | 0.0056 |
| 17 | `ma_cross_context__di_agree_dir` | 0.00028 | 0.0098 |
| 18 | `ma_cross_context__cusum_last_sign_s` | 0.00018 | 0.0173 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__atr_change_10` | 3.54 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 3.49 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 3.09 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 2.67 ✅ |
| `ma_geometry__dist_pct` | 2.38 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.18 ✅ |
| `ma_geometry__dist_z_50` | 2.10 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.99 ✅ |
| `ma_geometry_ext__dist_curv_10` | 1.94 ✅ |
| `ma_geometry__slope_short_streak` | 1.75 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.50 ✅ |
| `ma_cross_context__natr_14` | 1.38 ✅ |
| `ma_cross_context__adx_change_1` | 1.35 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.24 ✅ |
| `ma_cross_context__di_agree_dir` | 1.20 ✅ |
| `ma_geometry__lower_wick` | 1.20 ✅ |
| `ma_cross_context__cusum_last_sign_s` | 1.16 ✅ |
| `ma_geometry__efficiency_20` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=18, top_perm=0.00952, top_mi=0.4219, max_vif=3.54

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

![joint_ma_cross_context_natr_14](plots/joint_ma_cross_context_natr_14.png)

![joint_ma_geometry_dist_z_50](plots/joint_ma_geometry_dist_z_50.png)

![joint_ma_geometry_ext_slope_short_std_20](plots/joint_ma_geometry_ext_slope_short_std_20.png)
