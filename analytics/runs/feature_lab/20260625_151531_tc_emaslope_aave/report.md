# Feature Lab: tc_emaslope_aave

**Target:** `ema_slope_angle` {'ema_period': 50, 'horizon': 24}
**Pair:** `AAVE/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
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
| 1 | `strategy_metrics__kelly_72` | 0.04384 | 0.1656 |
| 2 | `strategy_metrics__cur_dd_72` | 0.03730 | 0.1737 |
| 3 | `strategy_metrics__cur_dd_24` | 0.02694 | 0.1814 |
| 4 | `prediction_proxy__ppx_consensus_24` | 0.02465 | 0.1521 |
| 5 | `smart_money__ob_bear_dist` | 0.01615 | 0.1864 |
| 6 | `returns__cum_ret_50` | 0.01462 | 0.2036 |
| 7 | `swing_position__dist_to_low_48` | 0.01306 | 0.1683 |
| 8 | `ichimoku__chikou_dist` | 0.01088 | 0.2164 |
| 9 | `prediction_proxy__ppx_consensus_96` | 0.01022 | 0.2388 |
| 10 | `macd_extended__macd_zscore_50` | 0.00764 | 0.2195 |
| 11 | `smart_money__ob_bull_dist` | 0.00682 | 0.1604 |
| 12 | `prediction_proxy__ppx_consensus_12` | 0.00629 | 0.1327 |
| 13 | `swing_position__dist_to_low_120` | 0.00541 | 0.1636 |
| 14 | `volume__mfi_28` | 0.00484 | 0.1519 |
| 15 | `trend__ema_dist_200` | 0.00427 | 0.1604 |
| 16 | `swing_position__swing_pos_48` | 0.00406 | 0.1915 |
| 17 | `swing_position__dist_to_low_240` | 0.00391 | 0.1685 |
| 18 | `smart_money__fvg_bear_count_50` | 0.00325 | 0.1867 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `prediction_proxy__ppx_consensus_24` | 7.67 ⚠️ |
| `ichimoku__chikou_dist` | 6.44 ⚠️ |
| `macd_extended__macd_zscore_50` | 6.43 ⚠️ |
| `swing_position__swing_pos_48` | 5.72 ⚠️ |
| `strategy_metrics__cur_dd_72` | 5.34 ⚠️ |
| `prediction_proxy__ppx_consensus_12` | 5.24 ⚠️ |
| `returns__cum_ret_50` | 4.79 ✅ |
| `volume__mfi_28` | 4.75 ✅ |
| `trend__ema_dist_200` | 4.61 ✅ |
| `strategy_metrics__kelly_72` | 3.69 ✅ |
| `strategy_metrics__cur_dd_24` | 3.52 ✅ |
| `swing_position__dist_to_low_120` | 3.34 ✅ |
| `prediction_proxy__ppx_consensus_96` | 3.10 ✅ |
| `swing_position__dist_to_low_48` | 2.85 ✅ |
| `swing_position__dist_to_low_240` | 2.32 ✅ |
| `smart_money__fvg_bear_count_50` | 1.97 ✅ |
| `smart_money__ob_bear_dist` | 1.16 ✅ |
| `smart_money__ob_bull_dist` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=18, top_perm=0.04384, top_mi=0.2388, max_vif=7.67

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

![joint_strategy_metrics_cur_dd_24](plots/joint_strategy_metrics_cur_dd_24.png)

![joint_strategy_metrics_cur_dd_72](plots/joint_strategy_metrics_cur_dd_72.png)

![joint_strategy_metrics_kelly_72](plots/joint_strategy_metrics_kelly_72.png)
