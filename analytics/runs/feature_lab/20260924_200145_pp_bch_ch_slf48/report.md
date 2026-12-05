# Feature Lab: pp_bch_ch_slf48

**Target:** `ma_cross_stop_survival` {'horizon': 48, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.01308 | 0.0178 |
| 2 | `ma_cross_context__pos_in_w1` | 0.01193 | 0.0021 |
| 3 | `ma_geometry__bar_range` | 0.00840 | 0.0194 |
| 4 | `ma_cross_context__vol_x_adx` | 0.00469 | 0.0183 |
| 5 | `ma_cross_context__atr_ratio_7_28` | 0.00424 | 0.0072 |
| 6 | `ma_cross_context__rvol_ratio_10_50` | 0.00342 | 0.0018 |
| 7 | `ma_geometry__upper_wick` | 0.00338 | 0.0000 |
| 8 | `ma_cross_context__dist_high_m1` | 0.00284 | 0.0100 |
| 9 | `ma_geometry__efficiency_20` | 0.00272 | 0.0181 |
| 10 | `ma_cross_context__bb_width_rank_200` | 0.00266 | 0.0092 |
| 11 | `ma_cross_context__atr_change_10` | 0.00235 | 0.0262 |
| 12 | `ma_geometry__dist_min_20` | 0.00201 | 0.0178 |
| 13 | `ma_geometry__n_cross_50` | 0.00200 | 0.0265 |
| 14 | `ma_geometry__dist_std_20` | 0.00145 | 0.0073 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__atr_change_10` | 3.77 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 3.77 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.50 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.32 ✅ |
| `ma_geometry__dist_std_20` | 2.23 ✅ |
| `ma_geometry__dist_min_20` | 2.14 ✅ |
| `ma_cross_context__vol_x_adx` | 2.07 ✅ |
| `ma_cross_context__parkinson_20` | 1.60 ✅ |
| `ma_geometry__bar_range` | 1.51 ✅ |
| `ma_cross_context__pos_in_w1` | 1.46 ✅ |
| `ma_cross_context__dist_high_m1` | 1.28 ✅ |
| `ma_geometry__upper_wick` | 1.25 ✅ |
| `ma_geometry__efficiency_20` | 1.21 ✅ |
| `ma_geometry__n_cross_50` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01308, top_mi=0.0265, max_vif=3.77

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_pos_in_w1](plots/joint_ma_cross_context_pos_in_w1.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)
