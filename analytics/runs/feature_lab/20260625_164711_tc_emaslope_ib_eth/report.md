# Feature Lab: tc_emaslope_ib_eth

**Target:** `ema_slope_angle` {'ema_period': 50, 'horizon': 24}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **440**
- After correlation prune: **305**
- After MI top-N: **50**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `prediction_proxy__ppx_consensus_48` | 0.02411 | 0.1673 |
| 2 | `smart_money__eqh_dist_50` | 0.01793 | 0.1745 |
| 3 | `strategy_metrics__cur_dd_72` | 0.01106 | 0.2471 |
| 4 | `volume__mfi_28` | 0.01099 | 0.1803 |
| 5 | `levels__dist_pdh` | 0.01006 | 0.2253 |
| 6 | `smart_money__bos_high_dist_20` | 0.00863 | 0.1962 |
| 7 | `trend__ema_dist_200` | 0.00643 | 0.1637 |
| 8 | `momentum__stoch_k_14` | 0.00448 | 0.1579 |
| 9 | `strategy_metrics__ret_skew_24` | 0.00387 | 0.1745 |
| 10 | `levels__dist_frac_l` | 0.00341 | 0.1572 |
| 11 | `swing_position__dist_to_high_16` | 0.00315 | 0.1572 |
| 12 | `strategy_metrics__cur_dd_24` | 0.00248 | 0.1880 |
| 13 | `smart_money__fvg_bull_support_dist` | 0.00242 | 0.1965 |
| 14 | `momentum__willr_28` | 0.00192 | 0.1887 |
| 15 | `volume__obv_change_10` | 0.00152 | 0.1611 |
| 16 | `momentum__roc_20` | 0.00136 | 0.1774 |
| 17 | `strategy_metrics__cur_dd_168` | 0.00134 | 0.1772 |
| 18 | `prediction_proxy__ppx_consensus_24` | 0.00113 | 0.1646 |
| 19 | `ichimoku__chikou_vs_cloud_bot_26` | 0.00103 | 0.1995 |
| 20 | `microstructure__cvd_change_20` | 0.00082 | 0.2536 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `momentum__willr_28` | 5.72 ⚠️ |
| `momentum__roc_20` | 5.03 ⚠️ |
| `levels__dist_pdh` | 4.81 ✅ |
| `smart_money__bos_high_dist_20` | 4.71 ✅ |
| `microstructure__cvd_change_20` | 4.55 ✅ |
| `swing_position__dist_to_high_16` | 4.02 ✅ |
| `smart_money__eqh_dist_50` | 3.97 ✅ |
| `smart_money__fvg_bull_support_dist` | 3.64 ✅ |
| `prediction_proxy__ppx_consensus_24` | 3.57 ✅ |
| `strategy_metrics__cur_dd_72` | 3.21 ✅ |
| `prediction_proxy__ppx_consensus_48` | 3.02 ✅ |
| `momentum__stoch_k_14` | 2.92 ✅ |
| `trend__ema_dist_200` | 2.88 ✅ |
| `strategy_metrics__cur_dd_24` | 2.80 ✅ |
| `volume__mfi_28` | 2.68 ✅ |
| `levels__dist_frac_l` | 2.14 ✅ |
| `ichimoku__chikou_vs_cloud_bot_26` | 1.82 ✅ |
| `strategy_metrics__cur_dd_168` | 1.80 ✅ |
| `strategy_metrics__ret_skew_24` | 1.42 ✅ |
| `volume__obv_change_10` | 1.19 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.02411, top_mi=0.2536, max_vif=5.72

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

![joint_prediction_proxy_ppx_consensus_48](plots/joint_prediction_proxy_ppx_consensus_48.png)

![joint_smart_money_eqh_dist_50](plots/joint_smart_money_eqh_dist_50.png)

![joint_strategy_metrics_cur_dd_72](plots/joint_strategy_metrics_cur_dd_72.png)
