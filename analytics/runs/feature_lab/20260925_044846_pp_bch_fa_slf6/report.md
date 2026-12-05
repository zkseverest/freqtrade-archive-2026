# Feature Lab: pp_bch_fa_slf6

**Target:** `ma_cross_stop_survival` {'horizon': 6, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.02610 | 0.0241 |
| 2 | `ma_geometry__lower_wick` | 0.01341 | 0.0037 |
| 3 | `ma_cross_context__dist_low_m1` | 0.00997 | 0.0024 |
| 4 | `ma_geometry__upper_wick` | 0.00974 | 0.0000 |
| 5 | `ma_cross_context__parkinson_20` | 0.00890 | 0.0041 |
| 6 | `ma_cross_context__dist_low_w1` | 0.00728 | 0.0189 |
| 7 | `ma_cross_context__bb_width_rank_200` | 0.00727 | 0.0085 |
| 8 | `ma_geometry__close_pos_in_bar` | 0.00693 | 0.0000 |
| 9 | `ma_cross_context__vol_x_adx` | 0.00638 | 0.0205 |
| 10 | `ma_geometry_ext__ribbon_width` | 0.00466 | 0.0125 |
| 11 | `ma_geometry__slope_short_10` | 0.00461 | 0.0000 |
| 12 | `ma_cross_context__dist_high_w1` | 0.00362 | 0.0066 |
| 13 | `ma_geometry__dist_lag1` | 0.00347 | 0.0000 |
| 14 | `ma_geometry__dist_z_50` | 0.00290 | 0.0049 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_rank_200` | 3.71 ✅ |
| `ma_cross_context__vol_x_adx` | 3.10 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.75 ✅ |
| `ma_geometry__dist_lag1` | 2.35 ✅ |
| `ma_geometry__close_pos_in_bar` | 2.31 ✅ |
| `ma_geometry__dist_z_50` | 1.82 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.77 ✅ |
| `ma_cross_context__parkinson_20` | 1.69 ✅ |
| `ma_cross_context__dist_low_m1` | 1.54 ✅ |
| `ma_cross_context__dist_high_w1` | 1.51 ✅ |
| `ma_cross_context__dist_low_w1` | 1.43 ✅ |
| `ma_geometry__lower_wick` | 1.30 ✅ |
| `ma_geometry__slope_short_10` | 1.28 ✅ |
| `ma_geometry__upper_wick` | 1.23 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02610, top_mi=0.0241, max_vif=3.71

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

![joint_ma_cross_context_dist_low_m1](plots/joint_ma_cross_context_dist_low_m1.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
