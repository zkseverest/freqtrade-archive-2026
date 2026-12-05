# Feature Lab: t3_eth_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 12, 'long': 48, 'kind': 'wma'}
**Pair:** `ETH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__vol_rank_200` | 0.06462 | 0.0302 |
| 2 | `ma_cross_context__bb_width_20` | 0.03433 | 0.0432 |
| 3 | `ma_cross_context__vol_x_adx` | 0.03141 | 0.0591 |
| 4 | `ma_geometry_ext__xlong_slope_20` | 0.01710 | 0.0343 |
| 5 | `ma_cross_context__gap_high_w1_m1` | 0.01356 | 0.0502 |
| 6 | `ma_cross_context__cusum_fill_pos_f` | 0.00730 | 0.0220 |
| 7 | `ma_geometry_ext__slope_rank_short_100` | 0.00709 | 0.0039 |
| 8 | `ma_cross_context__adx_slope_5` | 0.00634 | 0.0165 |
| 9 | `ma_cross_context__cusum_bars_since_s` | 0.00572 | 0.0501 |
| 10 | `ma_geometry_ext__px_above_short_frac_20` | 0.00514 | 0.0032 |
| 11 | `ma_cross_context__cusum_net_s` | 0.00455 | 0.0355 |
| 12 | `ma_cross_context__cusum_rate_96` | 0.00451 | 0.0133 |
| 13 | `ma_geometry__dist_std_20` | 0.00323 | 0.0196 |
| 14 | `ma_geometry__dist_min_20` | 0.00322 | 0.0564 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_min_20` | 4.74 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 3.22 ✅ |
| `ma_cross_context__vol_rank_200` | 2.70 ✅ |
| `ma_geometry__dist_std_20` | 2.61 ✅ |
| `ma_geometry_ext__slope_rank_short_100` | 2.52 ✅ |
| `ma_cross_context__vol_x_adx` | 2.48 ✅ |
| `ma_cross_context__cusum_net_s` | 1.87 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.86 ✅ |
| `ma_cross_context__bb_width_20` | 1.73 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.50 ✅ |
| `ma_cross_context__adx_slope_5` | 1.46 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.44 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.44 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.22 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.06462, top_mi=0.0591, max_vif=4.74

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)
