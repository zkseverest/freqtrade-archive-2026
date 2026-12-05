# Feature Lab: pp_bch_fa_mae18

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__parkinson_20` | 0.02260 | 0.0295 |
| 2 | `ma_geometry__slope_long_r2_20` | 0.00803 | 0.0250 |
| 3 | `ma_cross_context__vol_x_adx` | 0.00623 | 0.0087 |
| 4 | `ma_geometry_ext__ribbon_order` | 0.00576 | 0.0000 |
| 5 | `ma_cross_context__atr_change_10` | 0.00574 | 0.0162 |
| 6 | `ma_geometry__lower_wick` | 0.00482 | 0.0000 |
| 7 | `ma_geometry_ext__curv_long_10` | 0.00431 | 0.0266 |
| 8 | `ma_geometry__dist_lag3` | 0.00340 | 0.0069 |
| 9 | `ma_cross_context__range_w1` | 0.00293 | 0.0474 |
| 10 | `ma_geometry__bar_above_long` | 0.00187 | 0.0061 |
| 11 | `ma_cross_context__dist_high_w2` | 0.00152 | 0.0396 |
| 12 | `ma_cross_context__bb_width_rank_200` | 0.00150 | 0.0286 |
| 13 | `ma_geometry__slope_short_streak` | 0.00136 | 0.0000 |
| 14 | `ma_cross_context__dist_low_w1` | 0.00090 | 0.0389 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag3` | 4.53 ✅ |
| `ma_cross_context__dist_low_w1` | 4.49 ✅ |
| `ma_cross_context__range_w1` | 3.93 ✅ |
| `ma_geometry__bar_above_long` | 3.79 ✅ |
| `ma_geometry_ext__curv_long_10` | 2.51 ✅ |
| `ma_geometry_ext__ribbon_order` | 2.44 ✅ |
| `ma_cross_context__vol_x_adx` | 2.22 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.02 ✅ |
| `ma_cross_context__dist_high_w2` | 1.78 ✅ |
| `ma_geometry__slope_short_streak` | 1.62 ✅ |
| `ma_cross_context__parkinson_20` | 1.62 ✅ |
| `ma_cross_context__atr_change_10` | 1.53 ✅ |
| `ma_geometry__lower_wick` | 1.16 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02260, top_mi=0.0474, max_vif=4.53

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

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
