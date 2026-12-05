# Feature Lab: tc_emaslope_xrp

**Target:** `ema_slope_angle` {'ema_period': 50, 'horizon': 24}
**Pair:** `XRP/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **439**
- After correlation prune: **316**
- After MI top-N: **50**
- After permutation importance: **18**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `trend__dmn_14` | 0.02316 | 0.2730 |
| 2 | `strategy_metrics__cur_dd_168` | 0.02163 | 0.2035 |
| 3 | `returns__cum_ret_50` | 0.01427 | 0.2056 |
| 4 | `prediction_proxy__ppx_momentum_96` | 0.01371 | 0.2132 |
| 5 | `swing_position__dist_to_low_120` | 0.01342 | 0.2234 |
| 6 | `strategy_metrics__vov_72` | 0.01141 | 0.1947 |
| 7 | `strategy_metrics__kelly_24` | 0.00940 | 0.2145 |
| 8 | `multi_timeframe__4h_atr_pct` | 0.00905 | 0.1778 |
| 9 | `strategy_metrics__tail_ratio_24` | 0.00812 | 0.2741 |
| 10 | `smart_money__fvg_bull_support_dist` | 0.00756 | 0.1715 |
| 11 | `prediction_proxy__ppx_consensus_48` | 0.00737 | 0.2638 |
| 12 | `swing_position__dist_to_high_240` | 0.00621 | 0.2236 |
| 13 | `ichimoku__price_to_cloud_bot` | 0.00617 | 0.2709 |
| 14 | `momentum__roc_10` | 0.00599 | 0.2290 |
| 15 | `multi_timeframe__4h_adx` | 0.00455 | 0.1823 |
| 16 | `strategy_metrics__ret_skew_168` | 0.00445 | 0.2033 |
| 17 | `volatility__gk_vol_30` | 0.00419 | 0.2056 |
| 18 | `volatility__realized_vol_30` | 0.00401 | 0.1905 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `strategy_metrics__cur_dd_168` | 7.37 ⚠️ |
| `ichimoku__price_to_cloud_bot` | 6.95 ⚠️ |
| `returns__cum_ret_50` | 6.54 ⚠️ |
| `multi_timeframe__4h_atr_pct` | 6.52 ⚠️ |
| `prediction_proxy__ppx_consensus_48` | 5.57 ⚠️ |
| `volatility__realized_vol_30` | 5.45 ⚠️ |
| `trend__dmn_14` | 5.36 ⚠️ |
| `strategy_metrics__kelly_24` | 3.85 ✅ |
| `prediction_proxy__ppx_momentum_96` | 3.45 ✅ |
| `volatility__gk_vol_30` | 3.39 ✅ |
| `smart_money__fvg_bull_support_dist` | 2.85 ✅ |
| `swing_position__dist_to_high_240` | 2.75 ✅ |
| `strategy_metrics__vov_72` | 2.49 ✅ |
| `swing_position__dist_to_low_120` | 2.45 ✅ |
| `strategy_metrics__tail_ratio_24` | 2.40 ✅ |
| `momentum__roc_10` | 2.37 ✅ |
| `multi_timeframe__4h_adx` | 1.72 ✅ |
| `strategy_metrics__ret_skew_168` | 1.39 ✅ |

## Decision

**MODEL_LAB** — final=18, top_perm=0.02316, top_mi=0.2741, max_vif=7.37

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

![joint_returns_cum_ret_50](plots/joint_returns_cum_ret_50.png)

![joint_strategy_metrics_cur_dd_168](plots/joint_strategy_metrics_cur_dd_168.png)

![joint_trend_dmn_14](plots/joint_trend_dmn_14.png)
