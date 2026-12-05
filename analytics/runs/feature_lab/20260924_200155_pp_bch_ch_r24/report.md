# Feature Lab: pp_bch_ch_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__slope_short_r2_10` | 0.00881 | 0.0163 |
| 2 | `ma_cross_context__parkinson_20` | 0.00748 | 0.4740 |
| 3 | `ma_cross_context__cusum_fill_pos_s` | 0.00680 | 0.0124 |
| 4 | `ma_geometry__dist_lag3` | 0.00652 | 0.0168 |
| 5 | `ma_cross_context__dist_high_m1` | 0.00627 | 0.0303 |
| 6 | `ma_geometry__dist_pct` | 0.00578 | 0.0565 |
| 7 | `ma_geometry__bar_above_long` | 0.00492 | 0.0330 |
| 8 | `ma_cross_context__bars_since_low_w1` | 0.00480 | 0.0050 |
| 9 | `ma_geometry__dist_min_20` | 0.00477 | 0.0455 |
| 10 | `ma_cross_context__pos_in_m1` | 0.00388 | 0.0193 |
| 11 | `ma_cross_context__range_m1_over_w1` | 0.00349 | 0.0557 |
| 12 | `ma_cross_context__adx_slope_5` | 0.00292 | 0.0070 |
| 13 | `ma_geometry__dist_z_50` | 0.00276 | 0.0182 |
| 14 | `ma_cross_context__dist_high_w1` | 0.00275 | 0.0151 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_high_m1` | 6.58 ⚠️ |
| `ma_cross_context__pos_in_m1` | 4.70 ✅ |
| `ma_geometry__bar_above_long` | 3.42 ✅ |
| `ma_cross_context__dist_high_w1` | 3.16 ✅ |
| `ma_cross_context__range_m1_over_w1` | 3.08 ✅ |
| `ma_geometry__dist_z_50` | 2.88 ✅ |
| `ma_geometry__dist_lag3` | 2.72 ✅ |
| `ma_geometry__dist_pct` | 2.44 ✅ |
| `ma_geometry__dist_min_20` | 2.22 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.77 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.51 ✅ |
| `ma_cross_context__parkinson_20` | 1.17 ✅ |
| `ma_cross_context__adx_slope_5` | 1.10 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00881, top_mi=0.4740, max_vif=6.58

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
