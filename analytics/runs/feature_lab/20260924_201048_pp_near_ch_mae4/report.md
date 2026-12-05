# Feature Lab: pp_near_ch_mae4

**Target:** `ma_cross_quality` {'horizon': 4, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry_ext__bars_to_cross_est` | 0.02395 | 0.0250 |
| 2 | `ma_cross_context__adx_14` | 0.01373 | 0.0756 |
| 3 | `ma_cross_context__dist_low_w2` | 0.01274 | 0.0233 |
| 4 | `ma_geometry__dist_z_50` | 0.01254 | 0.0263 |
| 5 | `ma_geometry__slope_short_r2_10` | 0.01248 | 0.0026 |
| 6 | `ma_cross_context__adx_fast_slow` | 0.01043 | 0.0050 |
| 7 | `ma_cross_context__pos_in_w1` | 0.01008 | 0.0039 |
| 8 | `ma_geometry__body_to_range` | 0.00903 | 0.0051 |
| 9 | `ma_cross_context__parkinson_20` | 0.00608 | 0.0747 |
| 10 | `ma_geometry_ext__short_vs_mid` | 0.00494 | 0.0946 |
| 11 | `ma_cross_context__cusum_bars_since_f` | 0.00490 | 0.0411 |
| 12 | `ma_cross_context__cusum_flips_96` | 0.00458 | 0.0544 |
| 13 | `ma_cross_context__di_minus` | 0.00452 | 0.0014 |
| 14 | `ma_geometry__prev_state_len` | 0.00380 | 0.0156 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__short_vs_mid` | 3.63 ✅ |
| `ma_geometry__dist_z_50` | 3.48 ✅ |
| `ma_cross_context__di_minus` | 2.60 ✅ |
| `ma_cross_context__pos_in_w1` | 2.30 ✅ |
| `ma_cross_context__dist_low_w2` | 1.82 ✅ |
| `ma_cross_context__adx_14` | 1.40 ✅ |
| `ma_geometry__prev_state_len` | 1.37 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.30 ✅ |
| `ma_cross_context__parkinson_20` | 1.24 ✅ |
| `ma_geometry__body_to_range` | 1.21 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.20 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.20 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.16 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02395, top_mi=0.0946, max_vif=3.63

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

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_geometry_ext_bars_to_cross_est](plots/joint_ma_geometry_ext_bars_to_cross_est.png)
