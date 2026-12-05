# Feature Lab: pp_band_ch_r12

**Target:** `ma_cross_outcome` {'horizon': 12, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_cross_context__atr_change_10` | 0.02222 | 0.0175 |
| 2 | `ma_geometry__slope_short_10` | 0.01568 | 0.0574 |
| 3 | `ma_cross_context__di_plus` | 0.00767 | 0.0246 |
| 4 | `ma_geometry__efficiency_20` | 0.00746 | 0.0102 |
| 5 | `ma_cross_context__bars_since_high_w1` | 0.00704 | 0.0431 |
| 6 | `ma_geometry__slope_long_r2_20` | 0.00702 | 0.0220 |
| 7 | `ma_geometry_ext__bars_to_cross_est` | 0.00571 | 0.0221 |
| 8 | `ma_cross_context__dist_low_w2` | 0.00474 | 0.0227 |
| 9 | `ma_cross_context__adx_fast_slow` | 0.00442 | 0.0092 |
| 10 | `ma_geometry__body_to_range` | 0.00382 | 0.0386 |
| 11 | `ma_geometry__dist_acc` | 0.00344 | 0.0421 |
| 12 | `ma_cross_context__gap_high_w1_m1` | 0.00323 | 0.0318 |
| 13 | `ma_geometry__body` | 0.00314 | 0.0178 |
| 14 | `ma_cross_context__dist_low_w1` | 0.00288 | 0.0141 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__body` | 2.39 ✅ |
| `ma_cross_context__dist_low_w1` | 2.23 ✅ |
| `ma_geometry__dist_acc` | 2.10 ✅ |
| `ma_cross_context__dist_low_w2` | 2.05 ✅ |
| `ma_cross_context__di_plus` | 1.52 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.45 ✅ |
| `ma_cross_context__atr_change_10` | 1.31 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.15 ✅ |
| `ma_geometry__slope_short_10` | 1.14 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.08 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.08 ✅ |
| `ma_geometry__efficiency_20` | 1.05 ✅ |
| `ma_geometry__body_to_range` | 1.04 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02222, top_mi=0.0574, max_vif=2.39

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

![joint_ma_cross_context_atr_change_10](plots/joint_ma_cross_context_atr_change_10.png)

![joint_ma_cross_context_di_plus](plots/joint_ma_cross_context_di_plus.png)

![joint_ma_geometry_slope_short_10](plots/joint_ma_geometry_slope_short_10.png)
