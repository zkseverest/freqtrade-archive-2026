# Feature Lab: pp_near_kza_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__slope_long_5` | 0.01149 | 0.0000 |
| 2 | `ma_geometry_ext__px_vs_xlong` | 0.00917 | 0.0029 |
| 3 | `ma_cross_context__dist_low_w2` | 0.00893 | 0.0586 |
| 4 | `ma_cross_context__bars_since_high_w1` | 0.00839 | 0.0322 |
| 5 | `ma_geometry__close_pos_in_bar` | 0.00831 | 0.0000 |
| 6 | `ma_geometry__slope_long_r2_20` | 0.00738 | 0.0000 |
| 7 | `ma_geometry_ext__curv_short_5` | 0.00552 | 0.0618 |
| 8 | `ma_cross_context__vol_x_adx` | 0.00529 | 0.0247 |
| 9 | `ma_geometry__efficiency_20` | 0.00456 | 0.0057 |
| 10 | `ma_cross_context__pos_in_w2` | 0.00445 | 0.0131 |
| 11 | `ma_cross_context__gap_low_w1_m1` | 0.00417 | 0.0117 |
| 12 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00416 | 0.0129 |
| 13 | `ma_geometry_ext__dist_curv_10` | 0.00356 | 0.0064 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 6.22 ⚠️ |
| `ma_geometry_ext__dist_curv_10` | 4.80 ✅ |
| `ma_cross_context__pos_in_w2` | 4.38 ✅ |
| `ma_cross_context__dist_low_w2` | 2.51 ✅ |
| `ma_geometry_ext__curv_short_5` | 2.12 ✅ |
| `ma_geometry__close_pos_in_bar` | 2.01 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.57 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.37 ✅ |
| `ma_geometry__slope_long_5` | 1.16 ✅ |
| `ma_cross_context__vol_x_adx` | 1.14 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.13 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.11 ✅ |
| `ma_geometry__efficiency_20` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01149, top_mi=0.0618, max_vif=6.22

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

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_geometry_ext_px_vs_xlong](plots/joint_ma_geometry_ext_px_vs_xlong.png)

![joint_ma_geometry_slope_long_5](plots/joint_ma_geometry_slope_long_5.png)
