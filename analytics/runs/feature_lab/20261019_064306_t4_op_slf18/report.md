# Feature Lab: t4_op_slf18

**Target:** `ma_cross_stop_survival` {'horizon': 18, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `OP/USDT:USDT` | **TF:** `2h` | **Range:** `20230101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__lower_wick` | 0.01718 | 0.0000 |
| 2 | `ma_cross_context__dist_high_w2` | 0.01716 | 0.0268 |
| 3 | `ma_cross_context__adx_fast_slow` | 0.01462 | 0.0059 |
| 4 | `ma_cross_context__cusum_net_s` | 0.01104 | 0.0087 |
| 5 | `ma_geometry__n_cross_100` | 0.00913 | 0.0000 |
| 6 | `ma_geometry_ext__short_vs_mid` | 0.00876 | 0.0014 |
| 7 | `ma_cross_context__cusum_rate_96` | 0.00842 | 0.0064 |
| 8 | `ma_cross_context__cusum_fill_pos_s` | 0.00784 | 0.0200 |
| 9 | `ma_geometry__approach_gap` | 0.00541 | 0.0323 |
| 10 | `ma_cross_context__vol_x_adx` | 0.00476 | 0.0276 |
| 11 | `ma_geometry__dist_z_50` | 0.00465 | 0.0000 |
| 12 | `ma_geometry__dist_max_20` | 0.00446 | 0.0000 |
| 13 | `ma_geometry__slope_short_r2_10` | 0.00437 | 0.0000 |
| 14 | `ma_cross_context__adx_14` | 0.00365 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__short_vs_mid` | 6.56 ⚠️ |
| `ma_cross_context__cusum_net_s` | 4.70 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 3.91 ✅ |
| `ma_geometry__dist_z_50` | 3.62 ✅ |
| `ma_geometry__dist_max_20` | 3.39 ✅ |
| `ma_cross_context__adx_14` | 2.58 ✅ |
| `ma_cross_context__vol_x_adx` | 2.50 ✅ |
| `ma_cross_context__dist_high_w2` | 1.52 ✅ |
| `ma_geometry__n_cross_100` | 1.44 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.37 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.31 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.25 ✅ |
| `ma_geometry__approach_gap` | 1.16 ✅ |
| `ma_geometry__lower_wick` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01718, top_mi=0.0323, max_vif=6.56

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

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
