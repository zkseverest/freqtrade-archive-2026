# Feature Lab: zec5_e520_slf_h36

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `ZEC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_x_adx` | 0.02000 | 0.0196 |
| 2 | `ma_cross_context__range_w1` | 0.00964 | 0.0011 |
| 3 | `ma_geometry__approach_gap` | 0.00845 | 0.0009 |
| 4 | `ma_geometry__px_vs_long_pct` | 0.00578 | 0.0118 |
| 5 | `ma_geometry_ext__bars_to_cross_est` | 0.00492 | 0.0036 |
| 6 | `ma_geometry_ext__atr_vs_dist` | 0.00398 | 0.0127 |
| 7 | `ma_cross_context__atr_ratio_7_28` | 0.00380 | 0.0151 |
| 8 | `ma_cross_context__range_m1_over_w1` | 0.00379 | 0.0008 |
| 9 | `ma_geometry__slope_long_5` | 0.00364 | 0.0057 |
| 10 | `ma_cross_context__dist_high_w2` | 0.00348 | 0.0195 |
| 11 | `ma_cross_context__cusum_bars_since_s` | 0.00316 | 0.0193 |
| 12 | `ma_geometry__slope_short_r2_10` | 0.00277 | 0.0011 |
| 13 | `ma_cross_context__atr_change_10` | 0.00259 | 0.0170 |
| 14 | `ma_geometry__body` | 0.00238 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__bars_to_cross_est` | 3.64 ✅ |
| `ma_cross_context__atr_change_10` | 2.98 ✅ |
| `ma_geometry__body` | 2.96 ✅ |
| `ma_geometry__px_vs_long_pct` | 2.88 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 2.85 ✅ |
| `ma_geometry__approach_gap` | 2.57 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 2.27 ✅ |
| `ma_cross_context__range_w1` | 2.00 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.67 ✅ |
| `ma_cross_context__dist_high_w2` | 1.50 ✅ |
| `ma_cross_context__vol_x_adx` | 1.44 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.42 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.18 ✅ |
| `ma_geometry__slope_long_5` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02000, top_mi=0.0196, max_vif=3.64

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

![joint_ma_cross_context_range_w1](plots/joint_ma_cross_context_range_w1.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_approach_gap](plots/joint_ma_geometry_approach_gap.png)
