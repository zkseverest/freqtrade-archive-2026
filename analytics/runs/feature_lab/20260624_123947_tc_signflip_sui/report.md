# Feature Lab: tc_signflip_sui

**Target:** `sign_flip_rate` {'horizon': 24}
**Pair:** `SUI/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **439**
- After correlation prune: **314**
- After MI top-N: **50**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `strategy_metrics__ret_skew_168` | 0.04912 | 0.0957 |
| 2 | `strategy_metrics__ret_kurt_168` | 0.01516 | 0.1191 |
| 3 | `regime__ret_skew_50` | 0.01148 | 0.0877 |
| 4 | `impulse__atr_spike_5_20` | 0.01121 | 0.0792 |
| 5 | `smart_money__fvg_bull_count_50` | 0.01029 | 0.0957 |
| 6 | `multi_timeframe__4h_atr_pct` | 0.00836 | 0.1479 |
| 7 | `smart_money__fvg_bull_count_30` | 0.00762 | 0.1167 |
| 8 | `volatility__bb_width_50` | 0.00619 | 0.1059 |
| 9 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00447 | 0.0898 |
| 10 | `volume__cmf_20` | 0.00447 | 0.1084 |
| 11 | `strategy_metrics__ret_skew_72` | 0.00440 | 0.1204 |
| 12 | `prediction_proxy__ppx_flip_rate_24` | 0.00412 | 0.1287 |
| 13 | `levels__dist_round_c` | 0.00403 | 0.0932 |
| 14 | `macd_extended__macd_zscore_50` | 0.00395 | 0.0807 |
| 15 | `strategy_metrics__max_dd_72` | 0.00331 | 0.0801 |
| 16 | `impulse__mom_atr_3` | 0.00294 | 0.1075 |
| 17 | `momentum__cci_14` | 0.00290 | 0.0920 |
| 18 | `prediction_proxy__ppx_consensus_24` | 0.00227 | 0.0865 |
| 19 | `divergence__div_dir_rsi14_24` | 0.00188 | 0.0873 |
| 20 | `prediction_proxy__ppx_uncertainty_24` | 0.00113 | 0.0876 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__4h_atr_pct` | 4.55 ✅ |
| `macd_extended__macd_zscore_50` | 3.81 ✅ |
| `strategy_metrics__ret_skew_72` | 3.64 ✅ |
| `prediction_proxy__ppx_consensus_24` | 3.63 ✅ |
| `smart_money__fvg_bull_count_30` | 3.34 ✅ |
| `strategy_metrics__max_dd_72` | 3.27 ✅ |
| `regime__ret_skew_50` | 3.22 ✅ |
| `volatility__bb_width_50` | 3.09 ✅ |
| `smart_money__fvg_bull_count_50` | 2.97 ✅ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 2.05 ✅ |
| `momentum__cci_14` | 2.00 ✅ |
| `strategy_metrics__ret_skew_168` | 1.69 ✅ |
| `volume__cmf_20` | 1.60 ✅ |
| `prediction_proxy__ppx_uncertainty_24` | 1.51 ✅ |
| `strategy_metrics__ret_kurt_168` | 1.42 ✅ |
| `impulse__atr_spike_5_20` | 1.37 ✅ |
| `prediction_proxy__ppx_flip_rate_24` | 1.28 ✅ |
| `levels__dist_round_c` | 1.15 ✅ |
| `divergence__div_dir_rsi14_24` | 1.12 ✅ |
| `impulse__mom_atr_3` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.04912, top_mi=0.1479, max_vif=4.55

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

![joint_regime_ret_skew_50](plots/joint_regime_ret_skew_50.png)

![joint_strategy_metrics_ret_kurt_168](plots/joint_strategy_metrics_ret_kurt_168.png)

![joint_strategy_metrics_ret_skew_168](plots/joint_strategy_metrics_ret_skew_168.png)
