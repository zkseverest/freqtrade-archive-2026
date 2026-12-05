# Feature Lab: t3_btc_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `BTC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__adx_slope_5` | 0.01522 | 0.0162 |
| 2 | `ma_geometry__slope_short_r2_10` | 0.01387 | 0.0527 |
| 3 | `ma_cross_context__adx_14` | 0.01236 | 0.0151 |
| 4 | `ma_cross_context__adx_change_1` | 0.01002 | 0.0977 |
| 5 | `ma_cross_context__range_m1_over_w1` | 0.00951 | 0.0044 |
| 6 | `ma_geometry_ext__short_vs_mid` | 0.00558 | 0.0367 |
| 7 | `ma_geometry__dist_lag5` | 0.00364 | 0.0349 |
| 8 | `ma_geometry_ext__slope_short_std_20` | 0.00332 | 0.0090 |
| 9 | `ma_geometry__dist_std_20` | 0.00293 | 0.0476 |
| 10 | `ma_cross_context__vol_x_adx` | 0.00277 | 0.0666 |
| 11 | `ma_geometry__bar_range` | 0.00239 | 0.0235 |
| 12 | `ma_geometry__prev_state_len` | 0.00211 | 0.0387 |
| 13 | `ma_geometry__dist_max_20` | 0.00163 | 0.0288 |
| 14 | `ma_cross_context__cusum_bars_since_s` | 0.00130 | 0.0410 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__short_vs_mid` | 5.68 ⚠️ |
| `ma_geometry__dist_lag5` | 4.78 ✅ |
| `ma_geometry__dist_max_20` | 3.48 ✅ |
| `ma_cross_context__adx_change_1` | 3.41 ✅ |
| `ma_cross_context__adx_14` | 3.09 ✅ |
| `ma_cross_context__vol_x_adx` | 2.89 ✅ |
| `ma_cross_context__adx_slope_5` | 2.62 ✅ |
| `ma_geometry__dist_std_20` | 1.93 ✅ |
| `ma_geometry__bar_range` | 1.77 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.64 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.49 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.38 ✅ |
| `ma_geometry__prev_state_len` | 1.31 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.30 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01522, top_mi=0.0977, max_vif=5.68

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

![joint_ma_cross_context_adx_14](plots/joint_ma_cross_context_adx_14.png)

![joint_ma_cross_context_adx_slope_5](plots/joint_ma_cross_context_adx_slope_5.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
