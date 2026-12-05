# Feature Lab: pp_band_ch_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_geometry__bar_range` | 0.02233 | 0.0045 |
| 2 | `ma_cross_context__natr_14` | 0.01599 | 0.0139 |
| 3 | `ma_geometry__slope_long_r2_20` | 0.00939 | 0.0307 |
| 4 | `ma_cross_context__parkinson_20` | 0.00905 | 0.0043 |
| 5 | `ma_cross_context__dist_low_w2` | 0.00573 | 0.0017 |
| 6 | `ma_geometry__close_pos_in_bar` | 0.00437 | 0.0114 |
| 7 | `ma_cross_context__adx_fast_slow` | 0.00428 | 0.0025 |
| 8 | `ma_cross_context__break_w1_x_dir` | 0.00424 | 0.0160 |
| 9 | `ma_geometry_ext__mid_vs_long` | 0.00306 | 0.0130 |
| 10 | `ma_cross_context__dist_low_m1` | 0.00300 | 0.0084 |
| 11 | `ma_cross_context__rvol_ratio_10_50` | 0.00251 | 0.0103 |
| 12 | `ma_cross_context__bars_since_low_w1` | 0.00246 | 0.0234 |
| 13 | `ma_geometry__dist` | 0.00238 | 0.0028 |
| 14 | `ma_geometry_ext__atr_vs_dist` | 0.00231 | 0.0114 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__natr_14` | 5.65 ⚠️ |
| `ma_cross_context__parkinson_20` | 5.32 ⚠️ |
| `ma_cross_context__dist_low_w2` | 2.49 ✅ |
| `ma_cross_context__dist_low_m1` | 2.17 ✅ |
| `ma_geometry__dist` | 1.54 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.46 ✅ |
| `ma_geometry_ext__mid_vs_long` | 1.36 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.26 ✅ |
| `ma_geometry__bar_range` | 1.25 ✅ |
| `ma_cross_context__break_w1_x_dir` | 1.22 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.15 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.14 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.12 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02233, top_mi=0.0307, max_vif=5.65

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

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
