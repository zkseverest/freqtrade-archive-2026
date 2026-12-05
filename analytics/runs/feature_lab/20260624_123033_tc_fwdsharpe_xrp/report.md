# Feature Lab: tc_fwdsharpe_xrp

**Target:** `forward_sharpe` {'horizon': 24}
**Pair:** `XRP/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **439**
- After correlation prune: **317**
- After MI top-N: **50**
- After permutation importance: **17**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `levels__dist_round_c` | 0.02044 | 0.1163 |
| 2 | `strategy_metrics__win_rate_168` | 0.01970 | 0.0561 |
| 3 | `strategy_metrics__ret_skew_24` | 0.01318 | 0.0685 |
| 4 | `time__dom_cos` | 0.01259 | 0.1318 |
| 5 | `strategy_metrics__tail_ratio_72` | 0.01208 | 0.0569 |
| 6 | `multi_timeframe__1d_atr_pct` | 0.01141 | 0.0847 |
| 7 | `time__hours_to_friday_8utc` | 0.00943 | 0.0945 |
| 8 | `time__dom_sin` | 0.00797 | 0.0453 |
| 9 | `momentum__cci_28` | 0.00631 | 0.0465 |
| 10 | `trend__dmn_14` | 0.00482 | 0.0731 |
| 11 | `smart_money__bos_high_dist_10` | 0.00359 | 0.0486 |
| 12 | `prediction_proxy__ppx_flip_rate_96` | 0.00305 | 0.0782 |
| 13 | `strategy_metrics__cur_dd_72` | 0.00149 | 0.0783 |
| 14 | `swing_position__dist_to_high_240` | 0.00147 | 0.1241 |
| 15 | `swing_position__dist_to_low_240` | 0.00140 | 0.0743 |
| 16 | `impulse__range_expansion` | 0.00132 | 0.0819 |
| 17 | `microstructure__true_range_rel` | 0.00081 | 0.0531 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `microstructure__true_range_rel` | 3.77 ✅ |
| `strategy_metrics__cur_dd_72` | 3.08 ✅ |
| `trend__dmn_14` | 2.79 ✅ |
| `impulse__range_expansion` | 2.54 ✅ |
| `multi_timeframe__1d_atr_pct` | 1.95 ✅ |
| `strategy_metrics__tail_ratio_72` | 1.90 ✅ |
| `swing_position__dist_to_high_240` | 1.84 ✅ |
| `momentum__cci_28` | 1.73 ✅ |
| `strategy_metrics__win_rate_168` | 1.58 ✅ |
| `swing_position__dist_to_low_240` | 1.44 ✅ |
| `smart_money__bos_high_dist_10` | 1.43 ✅ |
| `time__dom_cos` | 1.39 ✅ |
| `strategy_metrics__ret_skew_24` | 1.35 ✅ |
| `prediction_proxy__ppx_flip_rate_96` | 1.16 ✅ |
| `time__dom_sin` | 1.10 ✅ |
| `time__hours_to_friday_8utc` | 1.10 ✅ |
| `levels__dist_round_c` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=17, top_perm=0.02044, top_mi=0.1318, max_vif=3.77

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

![joint_levels_dist_round_c](plots/joint_levels_dist_round_c.png)

![joint_strategy_metrics_ret_skew_24](plots/joint_strategy_metrics_ret_skew_24.png)

![joint_strategy_metrics_win_rate_168](plots/joint_strategy_metrics_win_rate_168.png)
