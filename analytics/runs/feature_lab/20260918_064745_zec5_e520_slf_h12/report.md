# Feature Lab: zec5_e520_slf_h12

**Target:** `ma_cross_stop_survival` {'horizon': 12, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 5, 'long': 20, 'kind': 'ema'}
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
| 1 | `ma_geometry__lower_wick` | 0.01508 | 0.0041 |
| 2 | `ma_cross_context__range_w1` | 0.01059 | 0.0293 |
| 3 | `ma_geometry__body` | 0.00657 | 0.0039 |
| 4 | `ma_geometry__px_vs_long_pct` | 0.00657 | 0.0196 |
| 5 | `ma_cross_context__cusum_bars_since_s` | 0.00656 | 0.0060 |
| 6 | `ma_geometry__dist_std_20` | 0.00653 | 0.0134 |
| 7 | `ma_cross_context__adx_change_1` | 0.00607 | 0.0195 |
| 8 | `ma_cross_context__atr_change_10` | 0.00545 | 0.0153 |
| 9 | `ma_geometry__bar_above_long` | 0.00541 | 0.0131 |
| 10 | `ma_geometry__n_cross_50` | 0.00514 | 0.0094 |
| 11 | `ma_geometry__n_cross_100` | 0.00406 | 0.0244 |
| 12 | `ma_geometry_ext__px_vs_xlong` | 0.00366 | 0.0061 |
| 13 | `ma_geometry__dist_lag1` | 0.00344 | 0.0000 |
| 14 | `ma_geometry__upper_wick` | 0.00257 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__body` | 5.68 ⚠️ |
| `ma_geometry__px_vs_long_pct` | 4.01 ✅ |
| `ma_geometry__dist_lag1` | 3.25 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 3.20 ✅ |
| `ma_geometry__bar_above_long` | 2.81 ✅ |
| `ma_geometry__n_cross_50` | 1.84 ✅ |
| `ma_cross_context__range_w1` | 1.81 ✅ |
| `ma_geometry__dist_std_20` | 1.75 ✅ |
| `ma_geometry__n_cross_100` | 1.74 ✅ |
| `ma_cross_context__atr_change_10` | 1.38 ✅ |
| `ma_cross_context__adx_change_1` | 1.26 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.19 ✅ |
| `ma_geometry__lower_wick` | 1.16 ✅ |
| `ma_geometry__upper_wick` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01508, top_mi=0.0293, max_vif=5.68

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

![joint_ma_cross_context_range_w1](plots/joint_ma_cross_context_range_w1.png)

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
