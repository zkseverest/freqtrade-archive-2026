# Feature Lab: t3_xlm_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `XLM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry_ext__xlong_slope_20` | 0.01595 | 0.0692 |
| 2 | `ma_geometry__dist` | 0.01254 | 0.0388 |
| 3 | `ma_cross_context__bb_width_rank_200` | 0.01101 | 0.0444 |
| 4 | `ma_cross_context__dist_low_w2` | 0.01014 | 0.0350 |
| 5 | `ma_cross_context__cusum_fill_neg_s` | 0.00920 | 0.0290 |
| 6 | `ma_cross_context__range_m1_over_w1` | 0.00812 | 0.0051 |
| 7 | `ma_cross_context__adx_rank_200` | 0.00796 | 0.0316 |
| 8 | `ma_cross_context__cusum_net_s` | 0.00633 | 0.0319 |
| 9 | `ma_cross_context__cusum_fill_pos_f` | 0.00382 | 0.0126 |
| 10 | `ma_geometry__close_pos_in_bar` | 0.00368 | 0.0556 |
| 11 | `ma_geometry_ext__bars_to_cross_est` | 0.00353 | 0.0592 |
| 12 | `ma_geometry_ext__short_vs_mid` | 0.00310 | 0.0526 |
| 13 | `ma_cross_context__cusum_net_f` | 0.00273 | 0.0363 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_net_f` | 4.02 ✅ |
| `ma_cross_context__cusum_net_s` | 3.99 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 3.60 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 3.53 ✅ |
| `ma_geometry__dist` | 2.10 ✅ |
| `ma_geometry_ext__short_vs_mid` | 1.89 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.62 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.35 ✅ |
| `ma_cross_context__adx_rank_200` | 1.34 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.27 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 1.20 ✅ |
| `ma_cross_context__dist_low_w2` | 1.16 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01595, top_mi=0.0692, max_vif=4.02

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

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_geometry_dist](plots/joint_ma_geometry_dist.png)

![joint_ma_geometry_ext_xlong_slope_20](plots/joint_ma_geometry_ext_xlong_slope_20.png)
