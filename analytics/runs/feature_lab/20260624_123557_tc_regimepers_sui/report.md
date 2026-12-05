# Feature Lab: tc_regimepers_sui

**Target:** `regime_persistence` {'ema_fast': 50, 'ema_slow': 200, 'horizon': 24}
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
| 1 | `multi_timeframe__4h_adx` | 0.09247 | 0.0836 |
| 2 | `swing_position__dist_to_high_240` | 0.02292 | 0.0993 |
| 3 | `prediction_proxy__ppx_consensus_96` | 0.01874 | 0.0573 |
| 4 | `strategy_metrics__max_dd_168` | 0.01631 | 0.0953 |
| 5 | `volatility__bb_width_50` | 0.01412 | 0.0640 |
| 6 | `regime__trend_strength_100` | 0.01367 | 0.1057 |
| 7 | `sequence_patterns__trend_structure_10` | 0.01219 | 0.0705 |
| 8 | `levels__dist_pwh` | 0.01208 | 0.0745 |
| 9 | `strategy_metrics__max_dd_72` | 0.00991 | 0.1034 |
| 10 | `strategy_metrics__ret_skew_72` | 0.00837 | 0.0550 |
| 11 | `multi_timeframe__1d_trend` | 0.00827 | 0.0871 |
| 12 | `multi_timeframe__4h_ema_cross` | 0.00751 | 0.0576 |
| 13 | `strategy_metrics__calmar_168` | 0.00307 | 0.0848 |
| 14 | `sequence_patterns__outside_bar_density_20` | 0.00234 | 0.0538 |
| 15 | `strategy_metrics__kelly_168` | 0.00176 | 0.0743 |
| 16 | `speed__move_speed_atr_6` | 0.00159 | 0.0520 |
| 17 | `swing_position__dist_to_low_16` | 0.00139 | 0.0621 |
| 18 | `levels__dist_pwl` | 0.00047 | 0.0691 |
| 19 | `trend__adx_28` | 0.00039 | 0.0683 |
| 20 | `ichimoku__chikou_above_price` | 0.00033 | 0.0720 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `regime__trend_strength_100` | 7.76 ⚠️ |
| `levels__dist_pwh` | 7.18 ⚠️ |
| `strategy_metrics__kelly_168` | 6.63 ⚠️ |
| `swing_position__dist_to_high_240` | 6.46 ⚠️ |
| `strategy_metrics__calmar_168` | 5.93 ⚠️ |
| `strategy_metrics__max_dd_72` | 4.50 ✅ |
| `trend__adx_28` | 3.77 ✅ |
| `prediction_proxy__ppx_consensus_96` | 3.67 ✅ |
| `strategy_metrics__max_dd_168` | 3.41 ✅ |
| `multi_timeframe__4h_adx` | 3.38 ✅ |
| `volatility__bb_width_50` | 3.30 ✅ |
| `multi_timeframe__4h_ema_cross` | 3.00 ✅ |
| `multi_timeframe__1d_trend` | 2.26 ✅ |
| `swing_position__dist_to_low_16` | 1.85 ✅ |
| `sequence_patterns__trend_structure_10` | 1.74 ✅ |
| `levels__dist_pwl` | 1.72 ✅ |
| `ichimoku__chikou_above_price` | 1.55 ✅ |
| `strategy_metrics__ret_skew_72` | 1.38 ✅ |
| `sequence_patterns__outside_bar_density_20` | 1.13 ✅ |
| `speed__move_speed_atr_6` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.09247, top_mi=0.1057, max_vif=7.76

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

![joint_multi_timeframe_4h_adx](plots/joint_multi_timeframe_4h_adx.png)

![joint_prediction_proxy_ppx_consensus_96](plots/joint_prediction_proxy_ppx_consensus_96.png)

![joint_swing_position_dist_to_high_240](plots/joint_swing_position_dist_to_high_240.png)
