# Feature Lab: tc_emaslope_ob_sui

**Target:** `ema_slope_angle` {'ema_period': 50, 'horizon': 24}
**Pair:** `SUI/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **437**
- After correlation prune: **310**
- After MI top-N: **50**
- After permutation importance: **17**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `strategy_metrics__vov_168` | 0.03863 | 0.1469 |
| 2 | `smart_money__fvg_bear_resist_dist` | 0.02957 | 0.2831 |
| 3 | `trend__dmn_14` | 0.01629 | 0.2390 |
| 4 | `strategy_metrics__cur_dd_72` | 0.01234 | 0.1673 |
| 5 | `smart_money__fvg_bull_count_30` | 0.00995 | 0.1463 |
| 6 | `strategy_metrics__max_dd_72` | 0.00819 | 0.1617 |
| 7 | `smart_money__ob_bull_dist` | 0.00774 | 0.1772 |
| 8 | `smart_money__eqh_dist_50` | 0.00693 | 0.1498 |
| 9 | `microstructure__vwap_dist_24` | 0.00618 | 0.1682 |
| 10 | `volume__eom_14` | 0.00402 | 0.1621 |
| 11 | `momentum__stoch_k_14` | 0.00396 | 0.1293 |
| 12 | `prediction_proxy__ppx_consensus_12` | 0.00341 | 0.2160 |
| 13 | `smart_money__eql_dist_50` | 0.00325 | 0.2430 |
| 14 | `swing_position__swing_pos_120` | 0.00311 | 0.2524 |
| 15 | `strategy_metrics__cur_dd_168` | 0.00268 | 0.1656 |
| 16 | `swing_position__dist_to_high_240` | 0.00231 | 0.1426 |
| 17 | `multi_timeframe__4h_rsi_14` | 0.00130 | 0.1807 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `strategy_metrics__cur_dd_168` | 8.14 ⚠️ |
| `multi_timeframe__4h_rsi_14` | 6.79 ⚠️ |
| `smart_money__fvg_bear_resist_dist` | 5.34 ⚠️ |
| `swing_position__swing_pos_120` | 5.31 ⚠️ |
| `smart_money__eql_dist_50` | 4.93 ✅ |
| `strategy_metrics__cur_dd_72` | 4.70 ✅ |
| `trend__dmn_14` | 4.67 ✅ |
| `microstructure__vwap_dist_24` | 4.37 ✅ |
| `strategy_metrics__max_dd_72` | 4.04 ✅ |
| `prediction_proxy__ppx_consensus_12` | 3.57 ✅ |
| `momentum__stoch_k_14` | 3.15 ✅ |
| `smart_money__eqh_dist_50` | 2.96 ✅ |
| `swing_position__dist_to_high_240` | 2.60 ✅ |
| `smart_money__fvg_bull_count_30` | 2.30 ✅ |
| `volume__eom_14` | 1.76 ✅ |
| `strategy_metrics__vov_168` | 1.35 ✅ |
| `smart_money__ob_bull_dist` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=17, top_perm=0.03863, top_mi=0.2831, max_vif=8.14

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

![joint_smart_money_fvg_bear_resist_dist](plots/joint_smart_money_fvg_bear_resist_dist.png)

![joint_strategy_metrics_vov_168](plots/joint_strategy_metrics_vov_168.png)

![joint_trend_dmn_14](plots/joint_trend_dmn_14.png)
