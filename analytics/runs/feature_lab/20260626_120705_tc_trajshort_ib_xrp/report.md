# Feature Lab: tc_trajshort_ib_xrp

**Target:** `price_trajectory` {'mode': 'slope', 'normalize': True, 'points': [8, 16, 24]}
**Pair:** `XRP/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **440**
- After correlation prune: **314**
- After MI top-N: **50**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `strategy_metrics__tail_ratio_72` | 0.03567 | 0.1155 |
| 2 | `strategy_metrics__vov_24` | 0.02298 | 0.0468 |
| 3 | `volume__obv` | 0.02161 | 0.0583 |
| 4 | `swing_position__dist_to_low_120` | 0.01743 | 0.0512 |
| 5 | `strategy_metrics__max_dd_24` | 0.01630 | 0.0380 |
| 6 | `momentum__cci_28` | 0.01399 | 0.0474 |
| 7 | `volatility__realized_vol_30` | 0.01283 | 0.0556 |
| 8 | `levels__dist_roll120h` | 0.01132 | 0.0652 |
| 9 | `levels__dist_pwl` | 0.00803 | 0.0444 |
| 10 | `time__hour_sin` | 0.00737 | 0.0430 |
| 11 | `ichimoku__price_vs_cloud` | 0.00724 | 0.0622 |
| 12 | `prediction_proxy__ppx_uncertainty_48` | 0.00656 | 0.0635 |
| 13 | `smart_money__eql_count_20` | 0.00656 | 0.0385 |
| 14 | `divergence__div_corr_macd_24` | 0.00576 | 0.0748 |
| 15 | `sequence_patterns__hh_count_20` | 0.00574 | 0.0372 |
| 16 | `trend__adx_28` | 0.00539 | 0.0744 |
| 17 | `volatility__realized_vol_10` | 0.00346 | 0.0570 |
| 18 | `multi_timeframe__1d_ema_dist_20` | 0.00337 | 0.0611 |
| 19 | `prediction_proxy__ppx_uncertainty_12` | 0.00328 | 0.0392 |
| 20 | `returns__ret_lag_5` | 0.00109 | 0.0412 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility__realized_vol_30` | 1.37 ✅ |
| `volume__obv` | 1.34 ✅ |
| `strategy_metrics__max_dd_24` | 1.32 ✅ |
| `multi_timeframe__1d_ema_dist_20` | 1.27 ✅ |
| `volatility__realized_vol_10` | 1.25 ✅ |
| `divergence__div_corr_macd_24` | 1.25 ✅ |
| `smart_money__eql_count_20` | 1.17 ✅ |
| `trend__adx_28` | 1.16 ✅ |
| `levels__dist_pwl` | 1.12 ✅ |
| `prediction_proxy__ppx_uncertainty_12` | 1.09 ✅ |
| `strategy_metrics__vov_24` | 1.08 ✅ |
| `levels__dist_roll120h` | 1.07 ✅ |
| `prediction_proxy__ppx_uncertainty_48` | 1.03 ✅ |
| `ichimoku__price_vs_cloud` | 1.02 ✅ |
| `strategy_metrics__tail_ratio_72` | 1.02 ✅ |
| `sequence_patterns__hh_count_20` | 1.01 ✅ |
| `swing_position__dist_to_low_120` | 1.01 ✅ |
| `momentum__cci_28` | 1.01 ✅ |
| `time__hour_sin` | 1.00 ✅ |
| `returns__ret_lag_5` | 1.00 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.03567, top_mi=0.1155, max_vif=1.37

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

![joint_strategy_metrics_tail_ratio_72](plots/joint_strategy_metrics_tail_ratio_72.png)

![joint_strategy_metrics_vov_24](plots/joint_strategy_metrics_vov_24.png)

![joint_volume_obv](plots/joint_volume_obv.png)
