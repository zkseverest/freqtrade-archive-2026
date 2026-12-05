# Feature Lab: dt_pp_absret_sui

**Target:** `abs_return` {'horizon': 24, 'atr_period': 14}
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
| 1 | `smart_money__fvg_bull_count_50` | 0.04583 | 0.0558 |
| 2 | `strategy_metrics__vov_72` | 0.03431 | 0.0798 |
| 3 | `strategy_metrics__ret_skew_168` | 0.03130 | 0.0790 |
| 4 | `multi_timeframe__4h_atr_pct` | 0.02862 | 0.0508 |
| 5 | `time__hours_to_friday_8utc` | 0.02377 | 0.0519 |
| 6 | `strategy_metrics__calmar_24` | 0.02025 | 0.0814 |
| 7 | `ichimoku__cloud_thickness` | 0.01592 | 0.0640 |
| 8 | `impulse__atr_spike_5_20` | 0.01323 | 0.0625 |
| 9 | `levels__dist_pmh` | 0.01307 | 0.1051 |
| 10 | `strategy_metrics__calmar_168` | 0.01123 | 0.0651 |
| 11 | `momentum__cci_14` | 0.00935 | 0.0534 |
| 12 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00888 | 0.0976 |
| 13 | `levels__dist_round_f` | 0.00869 | 0.0610 |
| 14 | `strategy_metrics__win_rate_72` | 0.00790 | 0.0524 |
| 15 | `returns__ret_lag_3` | 0.00750 | 0.0796 |
| 16 | `smart_money__fvg_bear_count_30` | 0.00679 | 0.0487 |
| 17 | `volume__obv_change_50` | 0.00663 | 0.0783 |
| 18 | `volatility__realized_vol_30` | 0.00623 | 0.0809 |
| 19 | `swing_position__dist_to_high_240` | 0.00447 | 0.0453 |
| 20 | `smart_money__eqh_count_20` | 0.00389 | 0.0612 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__4h_atr_pct` | 5.98 ⚠️ |
| `volatility__realized_vol_30` | 4.44 ✅ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 3.58 ✅ |
| `levels__dist_pmh` | 2.43 ✅ |
| `swing_position__dist_to_high_240` | 2.33 ✅ |
| `strategy_metrics__win_rate_72` | 2.19 ✅ |
| `strategy_metrics__vov_72` | 2.07 ✅ |
| `strategy_metrics__calmar_168` | 1.94 ✅ |
| `momentum__cci_14` | 1.92 ✅ |
| `strategy_metrics__calmar_24` | 1.89 ✅ |
| `volume__obv_change_50` | 1.87 ✅ |
| `smart_money__fvg_bull_count_50` | 1.68 ✅ |
| `strategy_metrics__ret_skew_168` | 1.54 ✅ |
| `smart_money__fvg_bear_count_30` | 1.51 ✅ |
| `impulse__atr_spike_5_20` | 1.44 ✅ |
| `ichimoku__cloud_thickness` | 1.30 ✅ |
| `time__hours_to_friday_8utc` | 1.15 ✅ |
| `smart_money__eqh_count_20` | 1.12 ✅ |
| `returns__ret_lag_3` | 1.10 ✅ |
| `levels__dist_round_f` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.04583, top_mi=0.1051, max_vif=5.98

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

![joint_smart_money_fvg_bull_count_50](plots/joint_smart_money_fvg_bull_count_50.png)

![joint_strategy_metrics_ret_skew_168](plots/joint_strategy_metrics_ret_skew_168.png)

![joint_strategy_metrics_vov_72](plots/joint_strategy_metrics_vov_72.png)
