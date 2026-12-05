# Feature Lab: pp_band_khb_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **126**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__range_m1_over_w1` | 0.04659 | 0.0469 |
| 2 | `ma_geometry__slope_short_streak` | 0.01467 | 0.0305 |
| 3 | `ma_cross_context__bars_since_high_w1` | 0.01456 | 0.0170 |
| 4 | `ma_cross_context__bars_since_low_w1` | 0.01424 | 0.0448 |
| 5 | `ma_geometry_ext__px_above_short_frac_20` | 0.01209 | 0.0123 |
| 6 | `ma_cross_context__adx_slope_5` | 0.01066 | 0.0874 |
| 7 | `ma_geometry_ext__bars_to_cross_est` | 0.01065 | 0.0231 |
| 8 | `ma_geometry__dist` | 0.00999 | 0.0415 |
| 9 | `ma_cross_context__cusum_flips_96` | 0.00963 | 0.0285 |
| 10 | `ma_geometry__dist_max_20` | 0.00849 | 0.0865 |
| 11 | `ma_geometry__slope_long_20` | 0.00789 | 0.0429 |
| 12 | `ma_geometry__dist_pct_rank_200` | 0.00753 | 0.0712 |
| 13 | `ma_geometry__px_vs_long_pct` | 0.00567 | 0.0470 |
| 14 | `ma_geometry__bar_range` | 0.00467 | 0.0161 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_short_streak` | 6.29 ⚠️ |
| `ma_geometry_ext__px_above_short_frac_20` | 5.95 ⚠️ |
| `ma_geometry__dist_max_20` | 3.81 ✅ |
| `ma_geometry__px_vs_long_pct` | 3.59 ✅ |
| `ma_geometry__dist` | 3.13 ✅ |
| `ma_geometry__slope_long_20` | 2.11 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.89 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.81 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.49 ✅ |
| `ma_cross_context__adx_slope_5` | 1.41 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.35 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.26 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.16 ✅ |
| `ma_geometry__bar_range` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04659, top_mi=0.0874, max_vif=6.29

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

![joint_ma_cross_context_range_m1_over_w1](plots/joint_ma_cross_context_range_m1_over_w1.png)

![joint_ma_geometry_slope_short_streak](plots/joint_ma_geometry_slope_short_streak.png)
