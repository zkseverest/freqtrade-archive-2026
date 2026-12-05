# Feature Lab: tc_emaslope_sui

**Target:** `ema_slope_angle` {'ema_period': 50, 'horizon': 24}
**Pair:** `SUI/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **439**
- After correlation prune: **315**
- After MI top-N: **50**
- After permutation importance: **16**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `levels__dist_round_c` | 0.02234 | 0.1970 |
| 2 | `trend__macd` | 0.01382 | 0.2555 |
| 3 | `strategy_metrics__tail_ratio_24` | 0.00916 | 0.1737 |
| 4 | `strategy_metrics__calmar_72` | 0.00786 | 0.1692 |
| 5 | `strategy_metrics__max_dd_24` | 0.00646 | 0.1965 |
| 6 | `prediction_proxy__ppx_consensus_24` | 0.00556 | 0.2199 |
| 7 | `strategy_metrics__cur_dd_24` | 0.00524 | 0.1950 |
| 8 | `returns__cum_ret_50` | 0.00421 | 0.2322 |
| 9 | `levels__dist_pdl` | 0.00416 | 0.1983 |
| 10 | `multi_timeframe__1d_atr_pct` | 0.00374 | 0.2397 |
| 11 | `regime__ret_skew_50` | 0.00322 | 0.1597 |
| 12 | `strategy_metrics__calmar_24` | 0.00273 | 0.1918 |
| 13 | `strategy_metrics__max_dd_168` | 0.00245 | 0.1627 |
| 14 | `swing_position__swing_pos_48` | 0.00211 | 0.2156 |
| 15 | `multi_timeframe__4h_price_vs_ema200` | 0.00031 | 0.1633 |
| 16 | `smart_money__fvg_bear_resist_dist` | 0.00002 | 0.2069 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `trend__macd` | 8.01 ⚠️ |
| `returns__cum_ret_50` | 6.01 ⚠️ |
| `swing_position__swing_pos_48` | 4.83 ✅ |
| `multi_timeframe__1d_atr_pct` | 4.49 ✅ |
| `prediction_proxy__ppx_consensus_24` | 4.31 ✅ |
| `smart_money__fvg_bear_resist_dist` | 4.10 ✅ |
| `levels__dist_pdl` | 4.04 ✅ |
| `strategy_metrics__cur_dd_24` | 4.00 ✅ |
| `multi_timeframe__4h_price_vs_ema200` | 3.96 ✅ |
| `strategy_metrics__max_dd_168` | 3.73 ✅ |
| `strategy_metrics__calmar_24` | 3.51 ✅ |
| `strategy_metrics__max_dd_24` | 3.31 ✅ |
| `strategy_metrics__tail_ratio_24` | 2.64 ✅ |
| `strategy_metrics__calmar_72` | 2.61 ✅ |
| `regime__ret_skew_50` | 1.62 ✅ |
| `levels__dist_round_c` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=16, top_perm=0.02234, top_mi=0.2555, max_vif=8.01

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

![joint_strategy_metrics_tail_ratio_24](plots/joint_strategy_metrics_tail_ratio_24.png)

![joint_trend_macd](plots/joint_trend_macd.png)
