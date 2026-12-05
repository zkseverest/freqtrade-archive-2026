# Feature Lab: t3_xlm_r48

**Target:** `ma_cross_outcome` {'horizon': 48, 'sl_mult': 2.5, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `XLM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__cusum_net_s` | 0.01441 | 0.0404 |
| 2 | `ma_cross_context__rvol_ratio_10_50` | 0.01010 | 0.0396 |
| 3 | `ma_cross_context__adx_28` | 0.00824 | 0.0453 |
| 4 | `ma_geometry_ext__xlong_slope_20` | 0.00708 | 0.0114 |
| 5 | `ma_cross_context__range_m1_over_w1` | 0.00693 | 0.0731 |
| 6 | `ma_geometry__slope_short_streak` | 0.00631 | 0.0310 |
| 7 | `ma_cross_context__cusum_fill_pos_f` | 0.00571 | 0.0486 |
| 8 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00551 | 0.0244 |
| 9 | `ma_cross_context__bars_since_low_w1` | 0.00523 | 0.0345 |
| 10 | `ma_geometry_ext__atr_vs_dist` | 0.00499 | 0.0219 |
| 11 | `ma_geometry__efficiency_20` | 0.00273 | 0.0313 |
| 12 | `ma_cross_context__cusum_fill_pos_s` | 0.00270 | 0.0465 |
| 13 | `ma_cross_context__pos_in_w2` | 0.00269 | 0.0178 |
| 14 | `ma_geometry_ext__short_vs_mid` | 0.00218 | 0.0203 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_net_s` | 3.98 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 3.93 ✅ |
| `ma_geometry__slope_short_streak` | 3.64 ✅ |
| `ma_geometry_ext__short_vs_mid` | 3.51 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.35 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 1.34 ✅ |
| `ma_geometry__efficiency_20` | 1.29 ✅ |
| `ma_cross_context__pos_in_w2` | 1.27 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.27 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.24 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.23 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.22 ✅ |
| `ma_cross_context__adx_28` | 1.14 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01441, top_mi=0.0731, max_vif=3.98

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

![joint_ma_cross_context_adx_28](plots/joint_ma_cross_context_adx_28.png)

![joint_ma_cross_context_cusum_net_s](plots/joint_ma_cross_context_cusum_net_s.png)

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)
