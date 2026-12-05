# Feature Lab: fn3_XMR_slf

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.0, 'mode': 'sl_first', 'short': 5, 'long': 20, 'kind': 'sma', 'tp_mult': 5.0}
**Pair:** `XMR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **95**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__dist_acc` | 0.00799 | 0.0000 |
| 2 | `ma_geometry__dist` | 0.00741 | 0.0000 |
| 3 | `ma_cross_context__rvol_ratio_10_50` | 0.00632 | 0.0143 |
| 4 | `ma_cross_context__cusum_rate_96` | 0.00595 | 0.0339 |
| 5 | `ma_geometry__dist_pct_rank_200` | 0.00520 | 0.0142 |
| 6 | `ma_cross_context__pos_in_w2` | 0.00505 | 0.0242 |
| 7 | `ma_cross_context__adx_28` | 0.00452 | 0.0122 |
| 8 | `ma_cross_context__atr_change_10` | 0.00448 | 0.0233 |
| 9 | `ma_geometry__upper_wick` | 0.00312 | 0.0000 |
| 10 | `ma_geometry__dist_lag5` | 0.00297 | 0.0000 |
| 11 | `ma_cross_context__vol_x_adx` | 0.00259 | 0.0037 |
| 12 | `ma_cross_context__dist_low_w2` | 0.00244 | 0.0122 |
| 13 | `ma_geometry_ext__px_vs_xlong` | 0.00207 | 0.0056 |
| 14 | `ma_geometry__bar_above_long` | 0.00177 | 0.0108 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w2` | 4.35 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 3.78 ✅ |
| `ma_geometry__dist` | 3.37 ✅ |
| `ma_cross_context__dist_low_w2` | 3.23 ✅ |
| `ma_geometry__bar_above_long` | 3.20 ✅ |
| `ma_geometry__dist_lag5` | 2.51 ✅ |
| `ma_cross_context__vol_x_adx` | 2.29 ✅ |
| `ma_cross_context__adx_28` | 2.10 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.96 ✅ |
| `ma_cross_context__atr_change_10` | 1.80 ✅ |
| `ma_geometry__dist_acc` | 1.67 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.13 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.11 ✅ |
| `ma_geometry__upper_wick` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00799, top_mi=0.0339, max_vif=4.35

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

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)

![joint_ma_geometry_dist](plots/joint_ma_geometry_dist.png)

![joint_ma_geometry_dist_acc](plots/joint_ma_geometry_dist_acc.png)
