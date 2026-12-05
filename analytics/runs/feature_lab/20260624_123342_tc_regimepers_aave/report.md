# Feature Lab: tc_regimepers_aave

**Target:** `regime_persistence` {'ema_fast': 50, 'ema_slow': 200, 'horizon': 24}
**Pair:** `AAVE/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **439**
- After correlation prune: **316**
- After MI top-N: **50**
- After permutation importance: **17**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `swing_position__swing_pos_240` | 0.09064 | 0.1241 |
| 2 | `strategy_metrics__win_rate_24` | 0.05159 | 0.0655 |
| 3 | `multi_timeframe__4h_atr_pct` | 0.02566 | 0.0503 |
| 4 | `multi_timeframe__4h_adx` | 0.02281 | 0.0642 |
| 5 | `strategy_metrics__calmar_72` | 0.01734 | 0.0489 |
| 6 | `strategy_metrics__vov_168` | 0.01526 | 0.0453 |
| 7 | `impulse__cvd_impulse_3` | 0.01154 | 0.0559 |
| 8 | `prediction_proxy__ppx_flip_rate_96` | 0.01057 | 0.0499 |
| 9 | `multi_timeframe__4h_rsi_14` | 0.01016 | 0.0645 |
| 10 | `sequence_patterns__outside_bar_density_10` | 0.00982 | 0.0516 |
| 11 | `macd_extended__hist_velocity` | 0.00541 | 0.0440 |
| 12 | `levels__dist_pwl` | 0.00337 | 0.0602 |
| 13 | `strategy_metrics__max_dd_72` | 0.00324 | 0.0498 |
| 14 | `impulse__range_velocity` | 0.00241 | 0.0438 |
| 15 | `swing_position__dist_to_low_240` | 0.00222 | 0.0491 |
| 16 | `multi_timeframe__1d_trend` | 0.00196 | 0.0860 |
| 17 | `volatility__atr_ratio_200` | 0.00186 | 0.0430 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__4h_rsi_14` | 8.09 ⚠️ |
| `swing_position__swing_pos_240` | 7.22 ⚠️ |
| `multi_timeframe__4h_atr_pct` | 4.42 ✅ |
| `strategy_metrics__max_dd_72` | 4.40 ✅ |
| `swing_position__dist_to_low_240` | 4.24 ✅ |
| `strategy_metrics__calmar_72` | 3.59 ✅ |
| `levels__dist_pwl` | 3.20 ✅ |
| `volatility__atr_ratio_200` | 2.67 ✅ |
| `strategy_metrics__vov_168` | 1.87 ✅ |
| `multi_timeframe__4h_adx` | 1.87 ✅ |
| `strategy_metrics__win_rate_24` | 1.68 ✅ |
| `multi_timeframe__1d_trend` | 1.63 ✅ |
| `macd_extended__hist_velocity` | 1.45 ✅ |
| `prediction_proxy__ppx_flip_rate_96` | 1.19 ✅ |
| `impulse__cvd_impulse_3` | 1.09 ✅ |
| `sequence_patterns__outside_bar_density_10` | 1.03 ✅ |
| `impulse__range_velocity` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=17, top_perm=0.09064, top_mi=0.1241, max_vif=8.09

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

![joint_multi_timeframe_4h_atr_pct](plots/joint_multi_timeframe_4h_atr_pct.png)

![joint_strategy_metrics_win_rate_24](plots/joint_strategy_metrics_win_rate_24.png)

![joint_swing_position_swing_pos_240](plots/joint_swing_position_swing_pos_240.png)
