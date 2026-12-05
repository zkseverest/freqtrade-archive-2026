# Feature Lab: t3_1inch_slf36

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `1INCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__vol_x_adx` | 0.01720 | 0.0077 |
| 2 | `ma_cross_context__gap_low_w1_m1` | 0.01004 | 0.0209 |
| 3 | `ma_geometry__upper_wick` | 0.00869 | 0.0331 |
| 4 | `ma_cross_context__rvol_ratio_10_50` | 0.00761 | 0.0071 |
| 5 | `ma_geometry__approach_gap` | 0.00644 | 0.0307 |
| 6 | `ma_cross_context__cusum_bars_since_s` | 0.00535 | 0.0029 |
| 7 | `ma_geometry__slope_long_r2_20` | 0.00518 | 0.0187 |
| 8 | `ma_cross_context__parkinson_20` | 0.00481 | 0.0519 |
| 9 | `ma_geometry_ext__slope_rank_short_100` | 0.00429 | 0.0023 |
| 10 | `ma_geometry__dist_pct` | 0.00360 | 0.0000 |
| 11 | `ma_cross_context__dist_high_w2` | 0.00355 | 0.0163 |
| 12 | `ma_cross_context__range_w1` | 0.00353 | 0.0135 |
| 13 | `ma_geometry__body` | 0.00257 | 0.0086 |
| 14 | `ma_geometry_ext__px_above_short_frac_20` | 0.00185 | 0.0132 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_pct` | 2.74 ✅ |
| `ma_geometry_ext__slope_rank_short_100` | 2.15 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.94 ✅ |
| `ma_geometry__body` | 1.84 ✅ |
| `ma_cross_context__range_w1` | 1.73 ✅ |
| `ma_cross_context__dist_high_w2` | 1.62 ✅ |
| `ma_cross_context__vol_x_adx` | 1.59 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.41 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.30 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.23 ✅ |
| `ma_cross_context__parkinson_20` | 1.22 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.14 ✅ |
| `ma_geometry__approach_gap` | 1.14 ✅ |
| `ma_geometry__upper_wick` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01720, top_mi=0.0519, max_vif=2.74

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

![joint_ma_cross_context_gap_low_w1_m1](plots/joint_ma_cross_context_gap_low_w1_m1.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
