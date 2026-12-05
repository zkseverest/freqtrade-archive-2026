# Feature Lab: fn3_EGLD_slf

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.5, 'mode': 'sl_first', 'short': 10, 'long': 50, 'kind': 'wma', 'tp_mult': 5.0}
**Pair:** `EGLD/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry_ext__curv_short_5` | 0.01610 | 0.0153 |
| 2 | `ma_cross_context__parkinson_20` | 0.01474 | 0.0031 |
| 3 | `ma_cross_context__bb_width_20` | 0.01148 | 0.0051 |
| 4 | `ma_cross_context__gap_low_w1_m1` | 0.01006 | 0.0179 |
| 5 | `ma_geometry__slope_short_r2_10` | 0.00935 | 0.0056 |
| 6 | `ma_geometry__bar_range` | 0.00915 | 0.0054 |
| 7 | `ma_geometry__dist_lag5` | 0.00902 | 0.0000 |
| 8 | `ma_cross_context__cusum_fill_neg_f` | 0.00801 | 0.0493 |
| 9 | `ma_cross_context__dist_high_w2` | 0.00751 | 0.0446 |
| 10 | `ma_geometry__close_pos_in_bar` | 0.00543 | 0.0005 |
| 11 | `ma_cross_context__adx_14` | 0.00369 | 0.0077 |
| 12 | `ma_geometry__slope_long_5` | 0.00358 | 0.0067 |
| 13 | `ma_cross_context__cusum_bars_since_f` | 0.00310 | 0.0263 |
| 14 | `ma_cross_context__cusum_net_f` | 0.00290 | 0.0377 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_fill_neg_f` | 7.63 ⚠️ |
| `ma_cross_context__cusum_net_f` | 6.56 ⚠️ |
| `ma_geometry_ext__curv_short_5` | 6.54 ⚠️ |
| `ma_geometry__dist_lag5` | 6.41 ⚠️ |
| `ma_cross_context__bb_width_20` | 4.20 ✅ |
| `ma_cross_context__parkinson_20` | 3.84 ✅ |
| `ma_geometry__slope_long_5` | 3.18 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 3.18 ✅ |
| `ma_cross_context__dist_high_w2` | 1.70 ✅ |
| `ma_cross_context__adx_14` | 1.37 ✅ |
| `ma_geometry__bar_range` | 1.26 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.22 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.20 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01610, top_mi=0.0493, max_vif=7.63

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_ext_curv_short_5](plots/joint_ma_geometry_ext_curv_short_5.png)
