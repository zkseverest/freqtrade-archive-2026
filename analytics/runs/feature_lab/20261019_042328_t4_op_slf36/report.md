# Feature Lab: t4_op_slf36

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `OP/USDT:USDT` | **TF:** `2h` | **Range:** `20230101-20260101`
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
| 1 | `ma_cross_context__dist_low_m1` | 0.01896 | 0.0096 |
| 2 | `ma_cross_context__gap_low_w1_m1` | 0.01064 | 0.0009 |
| 3 | `ma_geometry_ext__slope_short_std_20` | 0.00957 | 0.0184 |
| 4 | `ma_cross_context__parkinson_20` | 0.00950 | 0.0000 |
| 5 | `ma_cross_context__cusum_net_s` | 0.00833 | 0.0027 |
| 6 | `ma_cross_context__pos_in_w2` | 0.00757 | 0.0227 |
| 7 | `ma_geometry__body_to_range` | 0.00745 | 0.0210 |
| 8 | `ma_cross_context__adx_14` | 0.00713 | 0.0000 |
| 9 | `ma_cross_context__pos_in_m1` | 0.00682 | 0.0149 |
| 10 | `ma_cross_context__vol_x_adx` | 0.00630 | 0.0271 |
| 11 | `ma_cross_context__adx_fast_slow` | 0.00577 | 0.0117 |
| 12 | `ma_geometry__lower_wick` | 0.00554 | 0.0090 |
| 13 | `ma_geometry__slope_long_r2_20` | 0.00499 | 0.0413 |
| 14 | `ma_geometry__bar_range` | 0.00436 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_low_m1` | 9.46 ⚠️ |
| `ma_cross_context__gap_low_w1_m1` | 8.56 ⚠️ |
| `ma_cross_context__vol_x_adx` | 2.58 ✅ |
| `ma_cross_context__pos_in_m1` | 2.50 ✅ |
| `ma_cross_context__adx_14` | 2.45 ✅ |
| `ma_geometry__lower_wick` | 2.19 ✅ |
| `ma_geometry__bar_range` | 2.06 ✅ |
| `ma_cross_context__pos_in_w2` | 1.97 ✅ |
| `ma_geometry__body_to_range` | 1.75 ✅ |
| `ma_cross_context__parkinson_20` | 1.58 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.57 ✅ |
| `ma_cross_context__cusum_net_s` | 1.40 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.28 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01896, top_mi=0.0413, max_vif=9.46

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

![joint_ma_cross_context_dist_low_m1](plots/joint_ma_cross_context_dist_low_m1.png)

![joint_ma_cross_context_gap_low_w1_m1](plots/joint_ma_cross_context_gap_low_w1_m1.png)

![joint_ma_geometry_ext_slope_short_std_20](plots/joint_ma_geometry_ext_slope_short_std_20.png)
