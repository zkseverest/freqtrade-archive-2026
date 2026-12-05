# Feature Lab: t2_ada_slf36

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 12, 'long': 48, 'kind': 'ema'}
**Pair:** `ADA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **88**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__range_w1` | 0.01620 | 0.0010 |
| 2 | `ma_cross_context__adx_change_1` | 0.01509 | 0.0278 |
| 3 | `ma_geometry_ext__px_above_short_frac_20` | 0.01371 | 0.0205 |
| 4 | `ma_cross_context__dist_low_m1` | 0.01218 | 0.0103 |
| 5 | `ma_geometry__dist_max_20` | 0.00977 | 0.0043 |
| 6 | `ma_cross_context__cusum_net_f` | 0.00856 | 0.0392 |
| 7 | `ma_cross_context__bars_since_high_w1` | 0.00780 | 0.0353 |
| 8 | `ma_cross_context__adx_rank_200` | 0.00566 | 0.0298 |
| 9 | `ma_cross_context__dist_high_w2` | 0.00467 | 0.0335 |
| 10 | `ma_geometry__upper_wick` | 0.00460 | 0.0092 |
| 11 | `ma_geometry__slope_short_r2_10` | 0.00426 | 0.0023 |
| 12 | `ma_geometry_ext__curv_short_5` | 0.00394 | 0.0307 |
| 13 | `ma_cross_context__pos_in_m1` | 0.00388 | 0.0200 |
| 14 | `ma_geometry__dist_std_20` | 0.00358 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_max_20` | 2.68 ✅ |
| `ma_cross_context__pos_in_m1` | 2.66 ✅ |
| `ma_cross_context__dist_low_m1` | 2.43 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 2.23 ✅ |
| `ma_geometry__dist_std_20` | 2.20 ✅ |
| `ma_cross_context__dist_high_w2` | 1.89 ✅ |
| `ma_geometry_ext__curv_short_5` | 1.80 ✅ |
| `ma_cross_context__range_w1` | 1.67 ✅ |
| `ma_cross_context__adx_rank_200` | 1.44 ✅ |
| `ma_cross_context__cusum_net_f` | 1.39 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.28 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.24 ✅ |
| `ma_cross_context__adx_change_1` | 1.12 ✅ |
| `ma_geometry__upper_wick` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01620, top_mi=0.0392, max_vif=2.68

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

![joint_ma_cross_context_adx_change_1](plots/joint_ma_cross_context_adx_change_1.png)

![joint_ma_cross_context_range_w1](plots/joint_ma_cross_context_range_w1.png)

![joint_ma_geometry_ext_px_above_short_frac_20](plots/joint_ma_geometry_ext_px_above_short_frac_20.png)
