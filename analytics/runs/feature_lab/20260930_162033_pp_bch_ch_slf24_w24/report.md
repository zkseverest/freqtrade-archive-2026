# Feature Lab: pp_bch_ch_slf24_w24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **100**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_x_adx` | 0.02278 | 0.0029 |
| 2 | `ma_cross_context__rvol_ratio_10_50` | 0.01128 | 0.0063 |
| 3 | `ma_geometry_ext__curv_long_10` | 0.01061 | 0.0209 |
| 4 | `ma_cross_context__dist_high_m1` | 0.00838 | 0.0041 |
| 5 | `ma_cross_context__range_w1` | 0.00804 | 0.0107 |
| 6 | `ma_cross_context__adx_28` | 0.00772 | 0.0228 |
| 7 | `ma_geometry__slope_long_20` | 0.00519 | 0.0000 |
| 8 | `ma_geometry__bar_above_long` | 0.00313 | 0.0403 |
| 9 | `ma_geometry__slope_long_3` | 0.00187 | 0.0000 |
| 10 | `ma_geometry__efficiency_20` | 0.00182 | 0.0000 |
| 11 | `ma_cross_context__cusum_flips_96` | 0.00165 | 0.0220 |
| 12 | `ma_geometry__slope_short_streak` | 0.00129 | 0.0000 |
| 13 | `ma_cross_context__break_w1` | 0.00128 | 0.0385 |
| 14 | `ma_geometry_ext__px_vs_xlong` | 0.00091 | 0.0130 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_20` | 9.05 ⚠️ |
| `ma_geometry__slope_long_3` | 6.68 ⚠️ |
| `ma_geometry_ext__curv_long_10` | 5.61 ⚠️ |
| `ma_geometry_ext__px_vs_xlong` | 5.23 ⚠️ |
| `ma_geometry__bar_above_long` | 3.35 ✅ |
| `ma_cross_context__vol_x_adx` | 2.29 ✅ |
| `ma_cross_context__adx_28` | 2.01 ✅ |
| `ma_geometry__slope_short_streak` | 1.93 ✅ |
| `ma_cross_context__range_w1` | 1.65 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.60 ✅ |
| `ma_cross_context__dist_high_m1` | 1.39 ✅ |
| `ma_cross_context__break_w1` | 1.36 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.09 ✅ |
| `ma_geometry__efficiency_20` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02278, top_mi=0.0403, max_vif=9.05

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

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_ext_curv_long_10](plots/joint_ma_geometry_ext_curv_long_10.png)
