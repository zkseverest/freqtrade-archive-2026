# Feature Lab: t2_qtum_r36_w24

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 1.5, 'tp_mult': 3.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `QTUM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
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
| 1 | `ma_geometry__upper_wick` | 0.00954 | 0.0503 |
| 2 | `ma_cross_context__cusum_fill_pos_s` | 0.00943 | 0.0331 |
| 3 | `ma_cross_context__dist_low_m1` | 0.00934 | 0.0608 |
| 4 | `ma_cross_context__adx_rank_200` | 0.00828 | 0.0473 |
| 5 | `ma_cross_context__cusum_align_f_s` | 0.00798 | 0.0224 |
| 6 | `ma_geometry_ext__xlong_slope_20` | 0.00693 | 0.0070 |
| 7 | `ma_cross_context__parkinson_20` | 0.00587 | 0.7342 |
| 8 | `ma_geometry__slope_short_streak` | 0.00573 | 0.0381 |
| 9 | `ma_cross_context__atr_ratio_7_28` | 0.00532 | 0.0195 |
| 10 | `ma_cross_context__dist_low_w1` | 0.00485 | 0.0551 |
| 11 | `ma_geometry__slope_long_r2_20` | 0.00464 | 0.0211 |
| 12 | `ma_cross_context__bb_width_20` | 0.00348 | 0.4144 |
| 13 | `ma_cross_context__cusum_bars_since_f` | 0.00346 | 0.0465 |
| 14 | `ma_cross_context__bb_width_rank_200` | 0.00336 | 0.1154 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 5.45 ⚠️ |
| `ma_cross_context__parkinson_20` | 3.83 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.30 ✅ |
| `ma_cross_context__dist_low_m1` | 1.56 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 1.46 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.35 ✅ |
| `ma_cross_context__adx_rank_200` | 1.35 ✅ |
| `ma_cross_context__dist_low_w1` | 1.33 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.30 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.28 ✅ |
| `ma_geometry__slope_short_streak` | 1.23 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.10 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.10 ✅ |
| `ma_geometry__upper_wick` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00954, top_mi=0.7342, max_vif=5.45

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

![joint_ma_cross_context_cusum_fill_pos_s](plots/joint_ma_cross_context_cusum_fill_pos_s.png)

![joint_ma_cross_context_dist_low_m1](plots/joint_ma_cross_context_dist_low_m1.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
