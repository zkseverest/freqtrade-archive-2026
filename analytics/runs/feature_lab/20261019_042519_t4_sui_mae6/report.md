# Feature Lab: t4_sui_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `SUI/USDT:USDT` | **TF:** `2h` | **Range:** `20240101-20260101`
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
| 1 | `ma_geometry_ext__atr_vs_dist` | 0.02118 | 0.0000 |
| 2 | `ma_geometry__close_pos_in_bar` | 0.01218 | 0.0160 |
| 3 | `ma_geometry__efficiency_20` | 0.01011 | 0.0000 |
| 4 | `ma_cross_context__adx_fast_slow` | 0.00671 | 0.0387 |
| 5 | `ma_cross_context__cusum_fill_neg_s` | 0.00589 | 0.0005 |
| 6 | `ma_cross_context__adx_14` | 0.00574 | 0.0728 |
| 7 | `ma_cross_context__atr_ratio_7_28` | 0.00568 | 0.0058 |
| 8 | `ma_geometry__n_cross_100` | 0.00520 | 0.0356 |
| 9 | `ma_geometry__slope_long_10` | 0.00502 | 0.0000 |
| 10 | `ma_cross_context__adx_slope_5` | 0.00325 | 0.0415 |
| 11 | `ma_geometry__bar_range` | 0.00324 | 0.0129 |
| 12 | `ma_geometry__lower_wick` | 0.00314 | 0.0000 |
| 13 | `ma_cross_context__cusum_last_sign_s` | 0.00312 | 0.0153 |
| 14 | `ma_geometry_ext__curv_short_5` | 0.00301 | 0.0385 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__curv_short_5` | 5.26 ⚠️ |
| `ma_geometry__slope_long_10` | 3.93 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 2.54 ✅ |
| `ma_cross_context__adx_14` | 1.92 ✅ |
| `ma_geometry__bar_range` | 1.79 ✅ |
| `ma_cross_context__cusum_last_sign_s` | 1.76 ✅ |
| `ma_geometry__lower_wick` | 1.66 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.65 ✅ |
| `ma_cross_context__adx_slope_5` | 1.62 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.49 ✅ |
| `ma_geometry__efficiency_20` | 1.43 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.35 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.23 ✅ |
| `ma_geometry__n_cross_100` | 1.19 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02118, top_mi=0.0728, max_vif=5.26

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

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)

![joint_ma_geometry_ext_atr_vs_dist](plots/joint_ma_geometry_ext_atr_vs_dist.png)
