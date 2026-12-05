# Feature Lab: pp_band_ch_tp36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__natr_14` | 0.02189 | 0.0069 |
| 2 | `ma_geometry__slope_short_10` | 0.01943 | 0.0012 |
| 3 | `ma_cross_context__parkinson_20` | 0.01795 | 0.0262 |
| 4 | `ma_cross_context__vol_rank_200` | 0.00987 | 0.0237 |
| 5 | `ma_cross_context__cusum_rate_96` | 0.00961 | 0.0021 |
| 6 | `ma_cross_context__di_minus` | 0.00742 | 0.0044 |
| 7 | `ma_geometry__dist_max_20` | 0.00613 | 0.0204 |
| 8 | `ma_cross_context__bars_since_low_w1` | 0.00558 | 0.0013 |
| 9 | `ma_cross_context__bars_since_high_w1` | 0.00513 | 0.0124 |
| 10 | `ma_cross_context__dist_high_w2` | 0.00458 | 0.0056 |
| 11 | `ma_cross_context__adx_fast_slow` | 0.00409 | 0.0009 |
| 12 | `ma_geometry_ext__xlong_slope_20` | 0.00300 | 0.0026 |
| 13 | `ma_geometry__slope_short_streak` | 0.00288 | 0.0000 |
| 14 | `ma_cross_context__range_m1_over_w1` | 0.00281 | 0.0015 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__natr_14` | 5.52 ⚠️ |
| `ma_cross_context__parkinson_20` | 5.18 ⚠️ |
| `ma_geometry_ext__xlong_slope_20` | 3.36 ✅ |
| `ma_cross_context__dist_high_w2` | 2.71 ✅ |
| `ma_cross_context__vol_rank_200` | 2.28 ✅ |
| `ma_cross_context__bars_since_high_w1` | 2.15 ✅ |
| `ma_geometry__dist_max_20` | 1.96 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.76 ✅ |
| `ma_geometry__slope_short_streak` | 1.63 ✅ |
| `ma_geometry__slope_short_10` | 1.61 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.54 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.43 ✅ |
| `ma_cross_context__di_minus` | 1.39 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.38 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02189, top_mi=0.0262, max_vif=5.52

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_slope_short_10](plots/joint_ma_geometry_slope_short_10.png)
