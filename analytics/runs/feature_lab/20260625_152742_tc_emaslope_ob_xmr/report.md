# Feature Lab: tc_emaslope_ob_xmr

**Target:** `ema_slope_angle` {'ema_period': 50, 'horizon': 24}
**Pair:** `XMR/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **442**
- After correlation prune: **311**
- After MI top-N: **50**
- After permutation importance: **18**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `strategy_metrics__kelly_72` | 0.13805 | 0.2033 |
| 2 | `returns__cum_ret_50` | 0.04687 | 0.2267 |
| 3 | `strategy_metrics__ret_skew_168` | 0.03745 | 0.2637 |
| 4 | `strategy_metrics__max_dd_168` | 0.02549 | 0.2345 |
| 5 | `momentum__roc_20` | 0.02125 | 0.1825 |
| 6 | `trend__macd` | 0.01900 | 0.2389 |
| 7 | `smart_money__fvg_bull_support_dist` | 0.01582 | 0.2334 |
| 8 | `prediction_proxy__ppx_consensus_96` | 0.01356 | 0.1730 |
| 9 | `levels__dist_pdl` | 0.01082 | 0.1779 |
| 10 | `ichimoku__tk_spread` | 0.00911 | 0.2352 |
| 11 | `returns__zscore_100` | 0.00648 | 0.2861 |
| 12 | `prediction_proxy__ppx_consensus_48` | 0.00575 | 0.2199 |
| 13 | `levels__dist_roll24l` | 0.00529 | 0.1973 |
| 14 | `strategy_metrics__calmar_72` | 0.00487 | 0.1950 |
| 15 | `strategy_metrics__calmar_24` | 0.00389 | 0.1904 |
| 16 | `strategy_metrics__cur_dd_72` | 0.00339 | 0.1637 |
| 17 | `microstructure__vwap_dist_24` | 0.00335 | 0.1851 |
| 18 | `prediction_proxy__ppx_consensus_12` | 0.00248 | 0.2158 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `trend__macd` | 8.69 ⚠️ |
| `microstructure__vwap_dist_24` | 8.64 ⚠️ |
| `returns__zscore_100` | 8.20 ⚠️ |
| `returns__cum_ret_50` | 7.22 ⚠️ |
| `prediction_proxy__ppx_consensus_48` | 7.03 ⚠️ |
| `strategy_metrics__kelly_72` | 6.70 ⚠️ |
| `momentum__roc_20` | 6.55 ⚠️ |
| `levels__dist_roll24l` | 6.28 ⚠️ |
| `strategy_metrics__calmar_72` | 5.66 ⚠️ |
| `prediction_proxy__ppx_consensus_12` | 5.55 ⚠️ |
| `levels__dist_pdl` | 5.03 ⚠️ |
| `ichimoku__tk_spread` | 4.61 ✅ |
| `strategy_metrics__cur_dd_72` | 4.01 ✅ |
| `strategy_metrics__calmar_24` | 3.61 ✅ |
| `smart_money__fvg_bull_support_dist` | 3.38 ✅ |
| `prediction_proxy__ppx_consensus_96` | 3.17 ✅ |
| `strategy_metrics__max_dd_168` | 1.70 ✅ |
| `strategy_metrics__ret_skew_168` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=18, top_perm=0.13805, top_mi=0.2861, max_vif=8.69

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

![joint_strategy_metrics_kelly_72](plots/joint_strategy_metrics_kelly_72.png)

![joint_strategy_metrics_ret_skew_168](plots/joint_strategy_metrics_ret_skew_168.png)
