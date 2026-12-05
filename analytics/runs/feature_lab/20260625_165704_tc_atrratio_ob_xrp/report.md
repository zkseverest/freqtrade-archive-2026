# Feature Lab: tc_atrratio_ob_xrp

**Target:** `atr_ratio` {'atr_period': 14, 'horizon': 24}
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
| 1 | `volatility__atr_ratio_200` | 0.14402 | 0.1712 |
| 2 | `time__is_sunday` | 0.08060 | 0.0837 |
| 3 | `regime__trend_strength_50` | 0.04459 | 0.1416 |
| 4 | `volatility__bb_width_50` | 0.04435 | 0.1449 |
| 5 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.03255 | 0.1671 |
| 6 | `strategy_metrics__kelly_168` | 0.03012 | 0.0804 |
| 7 | `trend__macd_hist` | 0.02915 | 0.0632 |
| 8 | `levels__dist_pml` | 0.02850 | 0.0927 |
| 9 | `strategy_metrics__max_dd_24` | 0.02398 | 0.0714 |
| 10 | `time__is_europe` | 0.02297 | 0.0685 |
| 11 | `time__hours_to_friday_8utc` | 0.01779 | 0.1330 |
| 12 | `momentum__cci_14` | 0.01694 | 0.1664 |
| 13 | `time__dom_sin` | 0.01421 | 0.1177 |
| 14 | `trend__adx_28` | 0.01282 | 0.1104 |
| 15 | `macd_extended__hist_energy_20` | 0.01092 | 0.0690 |
| 16 | `impulse__ema3_dist` | 0.00658 | 0.0666 |
| 17 | `swing_position__dist_to_low_240` | 0.00579 | 0.0975 |
| 18 | `sequence_patterns__range_expansion_10_50` | 0.00444 | 0.0915 |
| 19 | `impulse__atr_pct_5` | 0.00385 | 0.0712 |
| 20 | `macd_extended__hist_acceleration` | 0.00330 | 0.0653 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `strategy_metrics__max_dd_24` | 8.33 ⚠️ |
| `volatility__atr_ratio_200` | 7.94 ⚠️ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 6.59 ⚠️ |
| `volatility__bb_width_50` | 5.69 ⚠️ |
| `impulse__atr_pct_5` | 5.49 ⚠️ |
| `macd_extended__hist_energy_20` | 3.86 ✅ |
| `regime__trend_strength_50` | 3.82 ✅ |
| `momentum__cci_14` | 2.04 ✅ |
| `trend__adx_28` | 1.71 ✅ |
| `sequence_patterns__range_expansion_10_50` | 1.69 ✅ |
| `swing_position__dist_to_low_240` | 1.62 ✅ |
| `strategy_metrics__kelly_168` | 1.61 ✅ |
| `time__is_sunday` | 1.37 ✅ |
| `levels__dist_pml` | 1.20 ✅ |
| `time__hours_to_friday_8utc` | 1.17 ✅ |
| `trend__macd_hist` | 1.14 ✅ |
| `impulse__ema3_dist` | 1.12 ✅ |
| `macd_extended__hist_acceleration` | 1.11 ✅ |
| `time__dom_sin` | 1.11 ✅ |
| `time__is_europe` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.14402, top_mi=0.1712, max_vif=8.33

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

![joint_regime_trend_strength_50](plots/joint_regime_trend_strength_50.png)

![joint_time_is_sunday](plots/joint_time_is_sunday.png)

![joint_volatility_atr_ratio_200](plots/joint_volatility_atr_ratio_200.png)
