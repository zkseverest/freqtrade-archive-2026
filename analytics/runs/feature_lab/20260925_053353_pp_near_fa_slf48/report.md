# Feature Lab: pp_near_fa_slf48

**Target:** `ma_cross_stop_survival` {'horizon': 48, 'sl_mult': 1.5, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **97**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__adx_fast_slow` | 0.00757 | 0.0005 |
| 2 | `ma_geometry__dist_lag5` | 0.00564 | 0.0077 |
| 3 | `ma_cross_context__range_m1_over_w1` | 0.00523 | 0.0098 |
| 4 | `ma_cross_context__atr_change_10` | 0.00507 | 0.0092 |
| 5 | `ma_geometry__dist_z_50` | 0.00503 | 0.0017 |
| 6 | `ma_geometry__slope_long_20` | 0.00474 | 0.0079 |
| 7 | `ma_geometry__lower_wick` | 0.00466 | 0.0086 |
| 8 | `ma_cross_context__dist_high_w1` | 0.00438 | 0.0209 |
| 9 | `ma_cross_context__dist_high_w2` | 0.00405 | 0.0206 |
| 10 | `ma_cross_context__bb_width_rank_200` | 0.00296 | 0.0132 |
| 11 | `ma_geometry__dist_std_20` | 0.00295 | 0.0157 |
| 12 | `ma_geometry__bar_above_long` | 0.00286 | 0.0000 |
| 13 | `ma_cross_context__dist_low_w2` | 0.00229 | 0.0090 |
| 14 | `ma_cross_context__bb_width_20` | 0.00194 | 0.0088 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_high_w1` | 4.40 ✅ |
| `ma_geometry__slope_long_20` | 3.91 ✅ |
| `ma_cross_context__dist_high_w2` | 3.27 ✅ |
| `ma_geometry__dist_z_50` | 2.78 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.46 ✅ |
| `ma_geometry__dist_lag5` | 2.36 ✅ |
| `ma_geometry__bar_above_long` | 2.36 ✅ |
| `ma_cross_context__bb_width_20` | 2.22 ✅ |
| `ma_cross_context__dist_low_w2` | 2.00 ✅ |
| `ma_cross_context__atr_change_10` | 1.58 ✅ |
| `ma_geometry__dist_std_20` | 1.55 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.51 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.26 ✅ |
| `ma_geometry__lower_wick` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00757, top_mi=0.0209, max_vif=4.40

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

![joint_ma_cross_context_adx_fast_slow](plots/joint_ma_cross_context_adx_fast_slow.png)

![joint_ma_cross_context_range_m1_over_w1](plots/joint_ma_cross_context_range_m1_over_w1.png)

![joint_ma_geometry_dist_lag5](plots/joint_ma_geometry_dist_lag5.png)
