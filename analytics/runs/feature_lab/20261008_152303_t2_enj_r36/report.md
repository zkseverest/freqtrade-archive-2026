# Feature Lab: t2_enj_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.5, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `ENJ/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__lower_wick` | 0.01958 | 0.0000 |
| 2 | `ma_cross_context__adx_14` | 0.01897 | 0.0149 |
| 3 | `ma_geometry__slope_long_20` | 0.01684 | 0.0530 |
| 4 | `ma_cross_context__adx_slope_5` | 0.01256 | 0.0277 |
| 5 | `ma_cross_context__vol_x_adx` | 0.00930 | 0.0641 |
| 6 | `ma_cross_context__pos_in_w2` | 0.00804 | 0.0176 |
| 7 | `ma_geometry__dist_lag5` | 0.00673 | 0.0227 |
| 8 | `ma_geometry__bar_range` | 0.00627 | 0.0410 |
| 9 | `ma_cross_context__cusum_fill_pos_s` | 0.00603 | 0.0004 |
| 10 | `ma_cross_context__bars_since_low_w1` | 0.00515 | 0.0085 |
| 11 | `ma_geometry__close_pos_in_bar` | 0.00507 | 0.0058 |
| 12 | `ma_geometry__dist_max_20` | 0.00409 | 0.0615 |
| 13 | `ma_cross_context__adx_fast_slow` | 0.00408 | 0.0304 |
| 14 | `ma_geometry_ext__slope_short_std_20` | 0.00397 | 0.0300 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_20` | 4.13 ✅ |
| `ma_geometry__dist_lag5` | 3.68 ✅ |
| `ma_geometry__dist_max_20` | 3.66 ✅ |
| `ma_cross_context__adx_14` | 2.31 ✅ |
| `ma_cross_context__vol_x_adx` | 2.22 ✅ |
| `ma_cross_context__pos_in_w2` | 1.94 ✅ |
| `ma_geometry__lower_wick` | 1.56 ✅ |
| `ma_cross_context__adx_slope_5` | 1.53 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.46 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.44 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.43 ✅ |
| `ma_geometry__bar_range` | 1.37 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.34 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.23 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01958, top_mi=0.0641, max_vif=4.13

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

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)

![joint_ma_geometry_slope_long_20](plots/joint_ma_geometry_slope_long_20.png)
