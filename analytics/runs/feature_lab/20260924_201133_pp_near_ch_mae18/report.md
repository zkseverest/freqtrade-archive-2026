# Feature Lab: pp_near_ch_mae18

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__gap_low_w1_m1` | 0.01110 | 0.0249 |
| 2 | `ma_geometry_ext__ribbon_width` | 0.00701 | 0.0000 |
| 3 | `ma_geometry_ext__bars_to_cross_est` | 0.00667 | 0.0142 |
| 4 | `ma_cross_context__adx_change_1` | 0.00614 | 0.0081 |
| 5 | `ma_geometry_ext__slope_rank_short_100` | 0.00580 | 0.0387 |
| 6 | `ma_cross_context__adx_fast_slow` | 0.00385 | 0.0032 |
| 7 | `ma_geometry_ext__mid_vs_long` | 0.00376 | 0.0149 |
| 8 | `ma_cross_context__vol_rank_200` | 0.00371 | 0.0361 |
| 9 | `ma_cross_context__atr_ratio_7_28` | 0.00353 | 0.0149 |
| 10 | `ma_geometry__slope_short_r2_10` | 0.00294 | 0.0181 |
| 11 | `ma_geometry__efficiency_20` | 0.00271 | 0.0000 |
| 12 | `ma_cross_context__vol_x_adx` | 0.00260 | 0.0298 |
| 13 | `ma_geometry__close_pos_in_bar` | 0.00150 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__slope_rank_short_100` | 2.39 ✅ |
| `ma_cross_context__vol_rank_200` | 2.35 ✅ |
| `ma_cross_context__vol_x_adx` | 2.34 ✅ |
| `ma_geometry_ext__mid_vs_long` | 2.24 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.07 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.86 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.50 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.30 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.23 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.23 ✅ |
| `ma_cross_context__adx_change_1` | 1.20 ✅ |
| `ma_geometry__efficiency_20` | 1.19 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01110, top_mi=0.0387, max_vif=2.39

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

![joint_ma_geometry_ext_bars_to_cross_est](plots/joint_ma_geometry_ext_bars_to_cross_est.png)

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)
