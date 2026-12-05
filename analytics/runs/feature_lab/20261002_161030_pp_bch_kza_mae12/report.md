# Feature Lab: pp_bch_kza_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__atr_change_10` | 0.01846 | 0.0003 |
| 2 | `ma_cross_context__parkinson_20` | 0.01286 | 0.0288 |
| 3 | `ma_geometry__efficiency_20` | 0.01186 | 0.0000 |
| 4 | `ma_geometry__body` | 0.01075 | 0.0091 |
| 5 | `ma_cross_context__atr_ratio_7_28` | 0.00954 | 0.0054 |
| 6 | `ma_cross_context__cusum_fill_pos_s` | 0.00766 | 0.0193 |
| 7 | `ma_cross_context__vol_x_adx` | 0.00528 | 0.0180 |
| 8 | `ma_geometry_ext__xlong_slope_20` | 0.00453 | 0.0000 |
| 9 | `ma_geometry_ext__px_vs_mid` | 0.00377 | 0.0000 |
| 10 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00347 | 0.0362 |
| 11 | `ma_geometry__body_to_range` | 0.00304 | 0.0119 |
| 12 | `ma_cross_context__di_plus` | 0.00274 | 0.0182 |
| 13 | `ma_geometry__n_cross_50` | 0.00264 | 0.0250 |
| 14 | `ma_cross_context__break_w1_x_dir` | 0.00240 | 0.0008 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 7.31 ⚠️ |
| `ma_geometry__body` | 5.24 ⚠️ |
| `ma_cross_context__atr_change_10` | 3.25 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 3.17 ✅ |
| `ma_cross_context__di_plus` | 2.03 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.63 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 1.53 ✅ |
| `ma_cross_context__vol_x_adx` | 1.47 ✅ |
| `ma_cross_context__parkinson_20` | 1.25 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.22 ✅ |
| `ma_geometry__body_to_range` | 1.21 ✅ |
| `ma_cross_context__break_w1_x_dir` | 1.17 ✅ |
| `ma_geometry__n_cross_50` | 1.14 ✅ |
| `ma_geometry__efficiency_20` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01846, top_mi=0.0362, max_vif=7.31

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)
