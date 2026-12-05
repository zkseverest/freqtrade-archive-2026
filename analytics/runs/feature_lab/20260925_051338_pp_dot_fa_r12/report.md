# Feature Lab: pp_dot_fa_r12

**Target:** `ma_cross_outcome` {'horizon': 12, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__adx_fast_slow` | 0.01767 | 0.0315 |
| 2 | `ma_cross_context__bars_since_low_w1` | 0.01361 | 0.0095 |
| 3 | `ma_geometry__close_pos_in_bar` | 0.00541 | 0.0135 |
| 4 | `ma_geometry__bar_range` | 0.00492 | 0.0152 |
| 5 | `ma_cross_context__cusum_fill_pos_f` | 0.00409 | 0.0041 |
| 6 | `ma_geometry__n_cross_100` | 0.00360 | 0.0149 |
| 7 | `ma_cross_context__cusum_net_s` | 0.00273 | 0.0353 |
| 8 | `ma_geometry_ext__px_above_long_frac_50` | 0.00257 | 0.0086 |
| 9 | `ma_cross_context__cusum_flips_96` | 0.00223 | 0.0284 |
| 10 | `ma_geometry__dist_lag5` | 0.00213 | 0.0206 |
| 11 | `ma_geometry__slope_long_20` | 0.00192 | 0.0512 |
| 12 | `ma_geometry__dist_lag1` | 0.00174 | 0.0024 |
| 13 | `ma_geometry__slope_short_10` | 0.00166 | 0.0297 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag5` | 3.13 ✅ |
| `ma_geometry__slope_long_20` | 3.08 ✅ |
| `ma_geometry__dist_lag1` | 2.45 ✅ |
| `ma_geometry_ext__px_above_long_frac_50` | 2.11 ✅ |
| `ma_cross_context__cusum_net_s` | 1.95 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.91 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.75 ✅ |
| `ma_geometry__slope_short_10` | 1.63 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.29 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.10 ✅ |
| `ma_geometry__n_cross_100` | 1.09 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.09 ✅ |
| `ma_geometry__bar_range` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01767, top_mi=0.0512, max_vif=3.13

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

![joint_ma_cross_context_bars_since_low_w1](plots/joint_ma_cross_context_bars_since_low_w1.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)
