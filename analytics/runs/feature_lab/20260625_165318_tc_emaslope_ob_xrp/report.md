# Feature Lab: tc_emaslope_ob_xrp

**Target:** `ema_slope_angle` {'ema_period': 50, 'horizon': 24}
**Pair:** `XRP/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **437**
- After correlation prune: **314**
- After MI top-N: **50**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `macd_extended__macd_zscore_50` | 0.04799 | 0.1892 |
| 2 | `strategy_metrics__tail_ratio_72` | 0.03150 | 0.1760 |
| 3 | `strategy_metrics__ret_skew_168` | 0.01848 | 0.1843 |
| 4 | `multi_timeframe__4h_rsi_14` | 0.01434 | 0.1890 |
| 5 | `volume__obv` | 0.01096 | 0.1670 |
| 6 | `swing_position__dist_to_low_120` | 0.00902 | 0.2134 |
| 7 | `strategy_metrics__tail_ratio_24` | 0.00856 | 0.1405 |
| 8 | `strategy_metrics__kelly_72` | 0.00643 | 0.1866 |
| 9 | `momentum__rsi_21` | 0.00576 | 0.1685 |
| 10 | `strategy_metrics__tail_ratio_168` | 0.00558 | 0.1617 |
| 11 | `strategy_metrics__max_dd_24` | 0.00464 | 0.1678 |
| 12 | `prediction_proxy__ppx_consensus_12` | 0.00412 | 0.1494 |
| 13 | `swing_position__dist_to_low_48` | 0.00412 | 0.1737 |
| 14 | `multi_timeframe__1d_atr_pct` | 0.00404 | 0.1593 |
| 15 | `sequence_patterns__hh_count_20` | 0.00333 | 0.1503 |
| 16 | `volume__mfi_28` | 0.00306 | 0.1485 |
| 17 | `swing_position__swing_pos_240` | 0.00285 | 0.1646 |
| 18 | `multi_timeframe__4h_price_vs_ema200` | 0.00222 | 0.1520 |
| 19 | `strategy_metrics__profit_factor_24` | 0.00164 | 0.1334 |
| 20 | `strategy_metrics__calmar_24` | 0.00127 | 0.1371 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volume__obv` | 1.82 ✅ |
| `multi_timeframe__4h_price_vs_ema200` | 1.57 ✅ |
| `swing_position__swing_pos_240` | 1.08 ✅ |
| `multi_timeframe__4h_rsi_14` | 1.06 ✅ |
| `strategy_metrics__tail_ratio_168` | 1.05 ✅ |
| `macd_extended__macd_zscore_50` | 1.03 ✅ |
| `multi_timeframe__1d_atr_pct` | 1.03 ✅ |
| `strategy_metrics__ret_skew_168` | 1.02 ✅ |
| `strategy_metrics__calmar_24` | 1.02 ✅ |
| `strategy_metrics__kelly_72` | 1.02 ✅ |
| `sequence_patterns__hh_count_20` | 1.01 ✅ |
| `momentum__rsi_21` | 1.01 ✅ |
| `volume__mfi_28` | 1.01 ✅ |
| `strategy_metrics__profit_factor_24` | 1.01 ✅ |
| `strategy_metrics__tail_ratio_24` | 1.01 ✅ |
| `prediction_proxy__ppx_consensus_12` | 1.01 ✅ |
| `strategy_metrics__tail_ratio_72` | 1.00 ✅ |
| `swing_position__dist_to_low_120` | 1.00 ✅ |
| `swing_position__dist_to_low_48` | 1.00 ✅ |
| `strategy_metrics__max_dd_24` | 1.00 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.04799, top_mi=0.2134, max_vif=1.82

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

![joint_macd_extended_macd_zscore_50](plots/joint_macd_extended_macd_zscore_50.png)

![joint_strategy_metrics_ret_skew_168](plots/joint_strategy_metrics_ret_skew_168.png)

![joint_strategy_metrics_tail_ratio_72](plots/joint_strategy_metrics_tail_ratio_72.png)
