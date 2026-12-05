# Feature Lab: zec2h_e520_tp15_h24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mfe', 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `ZEC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.00924 | 0.0213 |
| 2 | `ma_cross_context__adx_change_1` | 0.00735 | 0.0115 |
| 3 | `ma_geometry__close_pos_in_bar` | 0.00464 | 0.0000 |
| 4 | `ma_cross_context__rvol_ratio_10_50` | 0.00397 | 0.0124 |
| 5 | `ma_cross_context__vol_rank_200` | 0.00355 | 0.0017 |
| 6 | `ma_cross_context__cusum_net_s` | 0.00320 | 0.0339 |
| 7 | `ma_geometry__px_vs_long_pct` | 0.00260 | 0.0000 |
| 8 | `ma_geometry_ext__ribbon_width` | 0.00215 | 0.0124 |
| 9 | `ma_geometry_ext__px_above_short_frac_20` | 0.00208 | 0.0216 |
| 10 | `ma_geometry_ext__xlong_slope_20` | 0.00150 | 0.0044 |
| 11 | `ma_cross_context__cusum_bars_since_s` | 0.00148 | 0.0075 |
| 12 | `ma_geometry__upper_wick` | 0.00132 | 0.0000 |
| 13 | `ma_cross_context__cusum_bars_since_f` | 0.00132 | 0.0213 |
| 14 | `ma_cross_context__atr_change_10` | 0.00115 | 0.0339 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__close_pos_in_bar` | 2.27 ✅ |
| `ma_geometry__px_vs_long_pct` | 2.26 ✅ |
| `ma_cross_context__cusum_net_s` | 2.20 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.05 ✅ |
| `ma_cross_context__atr_change_10` | 2.02 ✅ |
| `ma_cross_context__vol_rank_200` | 1.79 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.38 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.36 ✅ |
| `ma_cross_context__parkinson_20` | 1.30 ✅ |
| `ma_cross_context__adx_change_1` | 1.28 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 1.27 ✅ |
| `ma_geometry__upper_wick` | 1.24 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.16 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00924, top_mi=0.0339, max_vif=2.27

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)
