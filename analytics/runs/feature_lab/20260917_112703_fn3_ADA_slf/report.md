# Feature Lab: fn3_ADA_slf

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.5, 'mode': 'sl_first', 'short': 20, 'long': 100, 'kind': 'ema', 'tp_mult': 6.0}
**Pair:** `ADA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **87**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__bar_range` | 0.01516 | 0.0342 |
| 2 | `ma_cross_context__rvol_20` | 0.01269 | 0.0000 |
| 3 | `ma_geometry__body` | 0.00985 | 0.0075 |
| 4 | `ma_geometry__slope_short_r2_10` | 0.00891 | 0.0520 |
| 5 | `ma_cross_context__rvol_ratio_10_50` | 0.00871 | 0.0000 |
| 6 | `ma_geometry__dist_lag1` | 0.00840 | 0.0143 |
| 7 | `ma_cross_context__cusum_flips_96` | 0.00769 | 0.0061 |
| 8 | `ma_geometry_ext__dist_curv_10` | 0.00440 | 0.0384 |
| 9 | `ma_geometry__lower_wick` | 0.00408 | 0.0120 |
| 10 | `ma_geometry__body_to_range` | 0.00295 | 0.0000 |
| 11 | `ma_cross_context__adx_slope_5` | 0.00255 | 0.0043 |
| 12 | `ma_cross_context__squeeze_age` | 0.00198 | 0.0548 |
| 13 | `ma_geometry__n_cross_50` | 0.00047 | 0.0000 |
| 14 | `ma_geometry_ext__dist_reg_slope_10` | 0.00042 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag1` | 4.13 ✅ |
| `ma_geometry__lower_wick` | 3.15 ✅ |
| `ma_geometry__bar_range` | 2.82 ✅ |
| `ma_geometry_ext__dist_reg_slope_10` | 2.46 ✅ |
| `ma_geometry_ext__dist_curv_10` | 2.39 ✅ |
| `ma_geometry__body` | 1.78 ✅ |
| `ma_cross_context__rvol_20` | 1.73 ✅ |
| `ma_geometry__body_to_range` | 1.62 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.56 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.48 ✅ |
| `ma_geometry__n_cross_50` | 1.43 ✅ |
| `ma_cross_context__adx_slope_5` | 1.33 ✅ |
| `ma_cross_context__squeeze_age` | 1.19 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01516, top_mi=0.0548, max_vif=4.13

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

![joint_ma_cross_context_rvol_20](plots/joint_ma_cross_context_rvol_20.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)
