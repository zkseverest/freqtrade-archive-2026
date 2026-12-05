# Feature Lab: t3_1inch_slf18

**Target:** `ma_cross_stop_survival` {'horizon': 18, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `1INCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__vol_x_adx` | 0.02721 | 0.0004 |
| 2 | `ma_cross_context__parkinson_20` | 0.01407 | 0.0035 |
| 3 | `ma_cross_context__di_plus` | 0.00757 | 0.0003 |
| 4 | `ma_geometry__dist_pct` | 0.00729 | 0.0000 |
| 5 | `ma_geometry__efficiency_20` | 0.00720 | 0.0000 |
| 6 | `ma_cross_context__dist_low_w2` | 0.00605 | 0.0135 |
| 7 | `ma_cross_context__pos_in_m1` | 0.00599 | 0.0123 |
| 8 | `ma_geometry__body` | 0.00587 | 0.0139 |
| 9 | `ma_cross_context__adx_change_1` | 0.00517 | 0.0175 |
| 10 | `ma_geometry__bar_range` | 0.00469 | 0.0000 |
| 11 | `ma_geometry__slope_long_r2_20` | 0.00401 | 0.0000 |
| 12 | `ma_geometry__approach_gap` | 0.00367 | 0.0076 |
| 13 | `ma_geometry__slope_short_streak` | 0.00262 | 0.0000 |
| 14 | `ma_cross_context__bb_width_20` | 0.00255 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 3.71 ✅ |
| `ma_cross_context__parkinson_20` | 3.45 ✅ |
| `ma_geometry__dist_pct` | 2.59 ✅ |
| `ma_cross_context__di_plus` | 2.34 ✅ |
| `ma_geometry__body` | 2.08 ✅ |
| `ma_geometry__bar_range` | 1.65 ✅ |
| `ma_cross_context__dist_low_w2` | 1.46 ✅ |
| `ma_cross_context__vol_x_adx` | 1.44 ✅ |
| `ma_cross_context__adx_change_1` | 1.43 ✅ |
| `ma_geometry__slope_short_streak` | 1.40 ✅ |
| `ma_cross_context__pos_in_m1` | 1.38 ✅ |
| `ma_geometry__approach_gap` | 1.24 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.14 ✅ |
| `ma_geometry__efficiency_20` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02721, top_mi=0.0175, max_vif=3.71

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

![joint_ma_cross_context_di_plus](plots/joint_ma_cross_context_di_plus.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)
