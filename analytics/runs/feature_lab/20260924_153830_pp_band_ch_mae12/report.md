# Feature Lab: pp_band_ch_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__range_w1` | 0.01497 | 0.0074 |
| 2 | `ma_cross_context__atr_change_10` | 0.01002 | 0.0235 |
| 3 | `ma_cross_context__vol_x_adx` | 0.00992 | 0.0291 |
| 4 | `ma_cross_context__dist_low_m1` | 0.00966 | 0.0120 |
| 5 | `ma_geometry__lower_wick` | 0.00954 | 0.0000 |
| 6 | `ma_cross_context__vol_rank_200` | 0.00780 | 0.0402 |
| 7 | `ma_geometry__dist_lag5` | 0.00716 | 0.0000 |
| 8 | `ma_geometry__bar_range` | 0.00630 | 0.0000 |
| 9 | `ma_geometry__dist_std_20` | 0.00534 | 0.0065 |
| 10 | `ma_cross_context__cusum_bars_since_s` | 0.00489 | 0.0283 |
| 11 | `ma_cross_context__pos_in_w1` | 0.00445 | 0.0028 |
| 12 | `ma_geometry__slope_long_r2_20` | 0.00355 | 0.0324 |
| 13 | `ma_cross_context__natr_14` | 0.00319 | 0.0274 |
| 14 | `ma_geometry__bar_above_long` | 0.00318 | 0.0397 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_rank_200` | 2.70 ✅ |
| `ma_geometry__bar_above_long` | 2.21 ✅ |
| `ma_cross_context__vol_x_adx` | 2.20 ✅ |
| `ma_cross_context__range_w1` | 1.91 ✅ |
| `ma_cross_context__pos_in_w1` | 1.79 ✅ |
| `ma_geometry__dist_lag5` | 1.73 ✅ |
| `ma_geometry__dist_std_20` | 1.73 ✅ |
| `ma_cross_context__atr_change_10` | 1.67 ✅ |
| `ma_cross_context__natr_14` | 1.55 ✅ |
| `ma_cross_context__dist_low_m1` | 1.37 ✅ |
| `ma_geometry__bar_range` | 1.35 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.32 ✅ |
| `ma_geometry__lower_wick` | 1.32 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01497, top_mi=0.0402, max_vif=2.70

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

![joint_ma_cross_context_atr_change_10](plots/joint_ma_cross_context_atr_change_10.png)

![joint_ma_cross_context_range_w1](plots/joint_ma_cross_context_range_w1.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)
