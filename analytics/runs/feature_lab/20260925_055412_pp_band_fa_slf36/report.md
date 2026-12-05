# Feature Lab: pp_band_fa_slf36

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 1.5, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **REWORK**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.00456 | 0.0105 |
| 2 | `ma_geometry__body` | 0.00441 | 0.0000 |
| 3 | `ma_geometry__body_to_range` | 0.00418 | 0.0080 |
| 4 | `ma_geometry_ext__mid_vs_long` | 0.00332 | 0.0042 |
| 5 | `ma_geometry__prev_state_len` | 0.00330 | 0.0013 |
| 6 | `ma_geometry_ext__curv_long_10` | 0.00261 | 0.0233 |
| 7 | `ma_cross_context__range_m1_over_w1` | 0.00249 | 0.0154 |
| 8 | `ma_cross_context__atr_ratio_7_28` | 0.00245 | 0.0051 |
| 9 | `ma_cross_context__adx_fast_slow` | 0.00232 | 0.0077 |
| 10 | `ma_geometry_ext__slope_short_std_20` | 0.00207 | 0.0064 |
| 11 | `ma_cross_context__dist_low_w2` | 0.00180 | 0.0020 |
| 12 | `ma_cross_context__pos_in_m1` | 0.00180 | 0.0005 |
| 13 | `ma_geometry__dist_std_20` | 0.00177 | 0.0259 |
| 14 | `ma_cross_context__natr_14` | 0.00153 | 0.0051 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__parkinson_20` | 6.70 ⚠️ |
| `ma_cross_context__natr_14` | 6.38 ⚠️ |
| `ma_geometry_ext__slope_short_std_20` | 2.84 ✅ |
| `ma_geometry__dist_std_20` | 2.71 ✅ |
| `ma_cross_context__pos_in_m1` | 2.13 ✅ |
| `ma_cross_context__dist_low_w2` | 1.99 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.53 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.48 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.35 ✅ |
| `ma_geometry_ext__mid_vs_long` | 1.18 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.15 ✅ |
| `ma_geometry__prev_state_len` | 1.13 ✅ |
| `ma_geometry__body` | 1.11 ✅ |
| `ma_geometry__body_to_range` | 1.04 ✅ |

## Decision

**REWORK** — final=14, top_perm=0.00456, top_mi=0.0259, max_vif=6.70

**Next steps:**
- Добавить группу фич (microstructure / regime / derivatives)
- Снизить corr_threshold до 0.90 для большего разнообразия
- Увеличить mi_top_n до 50
- Попробовать use_reduced=false (сырые фичи без PCA)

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)
