# Feature Lab: dt_pp_sharpe_aave

**Target:** `forward_sharpe` {'horizon': 24}
**Pair:** `AAVE/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **439**
- After correlation prune: **317**
- After MI top-N: **50**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ichimoku__chikou_vs_cloud_bot_26` | 0.03115 | 0.0471 |
| 2 | `strategy_metrics__calmar_168` | 0.01996 | 0.0637 |
| 3 | `levels__dist_pwh` | 0.01325 | 0.0522 |
| 4 | `regime__choppiness_28` | 0.01320 | 0.0735 |
| 5 | `sequence_patterns__range_expansion_10_50` | 0.01204 | 0.0454 |
| 6 | `smart_money__fvg_bear_count_30` | 0.01126 | 0.1122 |
| 7 | `strategy_metrics__win_rate_72` | 0.01051 | 0.0483 |
| 8 | `returns__zscore_20` | 0.01036 | 0.0641 |
| 9 | `strategy_metrics__cur_dd_168` | 0.00617 | 0.0473 |
| 10 | `time__hours_to_friday_8utc` | 0.00572 | 0.0423 |
| 11 | `strategy_metrics__max_dd_168` | 0.00554 | 0.0486 |
| 12 | `strategy_metrics__vov_168` | 0.00444 | 0.0428 |
| 13 | `strategy_metrics__ret_kurt_72` | 0.00415 | 0.0586 |
| 14 | `volatility__bb_width_50` | 0.00361 | 0.0504 |
| 15 | `returns__ret_lag_13` | 0.00346 | 0.0413 |
| 16 | `trend__macd` | 0.00336 | 0.0382 |
| 17 | `sequence_patterns__inside_bar_density_10` | 0.00290 | 0.0477 |
| 18 | `impulse__rsi_5` | 0.00285 | 0.0419 |
| 19 | `multi_timeframe__4h_adx` | 0.00276 | 0.0439 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns__zscore_20` | 5.83 ⚠️ |
| `strategy_metrics__cur_dd_168` | 5.62 ⚠️ |
| `impulse__rsi_5` | 5.04 ⚠️ |
| `levels__dist_pwh` | 3.87 ✅ |
| `strategy_metrics__max_dd_168` | 3.39 ✅ |
| `ichimoku__chikou_vs_cloud_bot_26` | 3.11 ✅ |
| `trend__macd` | 3.00 ✅ |
| `strategy_metrics__calmar_168` | 2.82 ✅ |
| `volatility__bb_width_50` | 2.43 ✅ |
| `strategy_metrics__win_rate_72` | 1.89 ✅ |
| `smart_money__fvg_bear_count_30` | 1.86 ✅ |
| `multi_timeframe__4h_adx` | 1.66 ✅ |
| `regime__choppiness_28` | 1.59 ✅ |
| `strategy_metrics__vov_168` | 1.47 ✅ |
| `sequence_patterns__range_expansion_10_50` | 1.35 ✅ |
| `strategy_metrics__ret_kurt_72` | 1.10 ✅ |
| `time__hours_to_friday_8utc` | 1.09 ✅ |
| `returns__ret_lag_13` | 1.08 ✅ |
| `sequence_patterns__inside_bar_density_10` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.03115, top_mi=0.1122, max_vif=5.83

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

![joint_ichimoku_chikou_vs_cloud_bot_26](plots/joint_ichimoku_chikou_vs_cloud_bot_26.png)

![joint_levels_dist_pwh](plots/joint_levels_dist_pwh.png)

![joint_strategy_metrics_calmar_168](plots/joint_strategy_metrics_calmar_168.png)
