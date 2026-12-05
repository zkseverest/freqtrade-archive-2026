# Feature Lab: tc_atrratio_ob_sui

**Target:** `atr_ratio` {'atr_period': 14, 'horizon': 24}
**Pair:** `SUI/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **437**
- After correlation prune: **310**
- After MI top-N: **50**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time__hours_to_friday_8utc` | 0.08007 | 0.1191 |
| 2 | `swing_position__dist_to_high_240` | 0.04005 | 0.1118 |
| 3 | `strategy_metrics__vov_24` | 0.02670 | 0.1094 |
| 4 | `levels__dist_pml` | 0.01713 | 0.1049 |
| 5 | `volatility__realized_vol_30` | 0.01100 | 0.1420 |
| 6 | `strategy_metrics__ret_skew_24` | 0.00970 | 0.0810 |
| 7 | `strategy_metrics__max_dd_24` | 0.00833 | 0.0740 |
| 8 | `trend__adx_28` | 0.00772 | 0.0695 |
| 9 | `impulse__atr_pct_5` | 0.00661 | 0.1445 |
| 10 | `momentum__roc_20` | 0.00628 | 0.1172 |
| 11 | `levels__dist_roll120h` | 0.00520 | 0.0782 |
| 12 | `regime__vol_regime` | 0.00496 | 0.0620 |
| 13 | `volatility__atr_ratio_200` | 0.00393 | 0.1638 |
| 14 | `levels__dist_round_c` | 0.00376 | 0.0769 |
| 15 | `momentum__cci_14` | 0.00348 | 0.0570 |
| 16 | `smart_money__fvg_bull_count_30` | 0.00310 | 0.0559 |
| 17 | `volatility__realized_vol_10` | 0.00305 | 0.1694 |
| 18 | `time__hour_cos` | 0.00277 | 0.0776 |
| 19 | `time__is_friday` | 0.00209 | 0.0643 |
| 20 | `impulse__mom_atr_2` | 0.00135 | 0.0581 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility__realized_vol_10` | 4.63 ✅ |
| `volatility__realized_vol_30` | 3.80 ✅ |
| `impulse__atr_pct_5` | 3.72 ✅ |
| `volatility__atr_ratio_200` | 3.05 ✅ |
| `levels__dist_roll120h` | 2.94 ✅ |
| `swing_position__dist_to_high_240` | 2.59 ✅ |
| `strategy_metrics__max_dd_24` | 2.33 ✅ |
| `strategy_metrics__vov_24` | 1.91 ✅ |
| `smart_money__fvg_bull_count_30` | 1.85 ✅ |
| `momentum__roc_20` | 1.75 ✅ |
| `regime__vol_regime` | 1.62 ✅ |
| `momentum__cci_14` | 1.59 ✅ |
| `trend__adx_28` | 1.52 ✅ |
| `strategy_metrics__ret_skew_24` | 1.26 ✅ |
| `levels__dist_pml` | 1.18 ✅ |
| `impulse__mom_atr_2` | 1.14 ✅ |
| `time__hours_to_friday_8utc` | 1.14 ✅ |
| `levels__dist_round_c` | 1.10 ✅ |
| `time__is_friday` | 1.08 ✅ |
| `time__hour_cos` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.08007, top_mi=0.1694, max_vif=4.63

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

![joint_strategy_metrics_vov_24](plots/joint_strategy_metrics_vov_24.png)

![joint_swing_position_dist_to_high_240](plots/joint_swing_position_dist_to_high_240.png)

![joint_time_hours_to_friday_8utc](plots/joint_time_hours_to_friday_8utc.png)
