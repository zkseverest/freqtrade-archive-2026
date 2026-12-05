# Feature Lab: tc_signflip_eth

**Target:** `sign_flip_rate` {'horizon': 24}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **440**
- After correlation prune: **314**
- After MI top-N: **50**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `prediction_proxy__ppx_uncertainty_96` | 0.02485 | 0.0913 |
| 2 | `strategy_metrics__ret_kurt_168` | 0.01547 | 0.1246 |
| 3 | `multi_timeframe__4h_atr_pct` | 0.01503 | 0.0826 |
| 4 | `strategy_metrics__max_dd_168` | 0.00846 | 0.1396 |
| 5 | `impulse__wick_exhaustion_dn` | 0.00837 | 0.0859 |
| 6 | `speed__move_speed_atr_6` | 0.00736 | 0.0959 |
| 7 | `trend__adx_28` | 0.00688 | 0.0789 |
| 8 | `time__dow_sin` | 0.00608 | 0.0920 |
| 9 | `prediction_proxy__ppx_momentum_24` | 0.00579 | 0.0948 |
| 10 | `returns__ret_lag_5` | 0.00512 | 0.0907 |
| 11 | `strategy_metrics__vov_72` | 0.00491 | 0.1192 |
| 12 | `prediction_proxy__ppx_consensus_96` | 0.00447 | 0.1193 |
| 13 | `swing_position__dist_to_high_16` | 0.00421 | 0.1135 |
| 14 | `swing_position__swing_pos_240` | 0.00323 | 0.0839 |
| 15 | `smart_money__bos_high_dist_10` | 0.00299 | 0.0709 |
| 16 | `strategy_metrics__kelly_168` | 0.00156 | 0.1112 |
| 17 | `smart_money__fvg_bull_count_50` | 0.00117 | 0.1045 |
| 18 | `sequence_patterns__hh_count_10` | 0.00108 | 0.1134 |
| 19 | `sequence_patterns__dir_signature_4` | 0.00093 | 0.0698 |
| 20 | `macd_extended__hist_energy_20` | 0.00058 | 0.0953 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `swing_position__swing_pos_240` | 4.50 ✅ |
| `strategy_metrics__kelly_168` | 3.59 ✅ |
| `swing_position__dist_to_high_16` | 3.33 ✅ |
| `smart_money__bos_high_dist_10` | 3.07 ✅ |
| `prediction_proxy__ppx_consensus_96` | 2.89 ✅ |
| `multi_timeframe__4h_atr_pct` | 2.85 ✅ |
| `strategy_metrics__max_dd_168` | 2.57 ✅ |
| `prediction_proxy__ppx_momentum_24` | 2.30 ✅ |
| `strategy_metrics__vov_72` | 2.13 ✅ |
| `trend__adx_28` | 2.03 ✅ |
| `sequence_patterns__hh_count_10` | 1.87 ✅ |
| `smart_money__fvg_bull_count_50` | 1.70 ✅ |
| `prediction_proxy__ppx_uncertainty_96` | 1.66 ✅ |
| `macd_extended__hist_energy_20` | 1.61 ✅ |
| `strategy_metrics__ret_kurt_168` | 1.48 ✅ |
| `returns__ret_lag_5` | 1.17 ✅ |
| `time__dow_sin` | 1.13 ✅ |
| `sequence_patterns__dir_signature_4` | 1.13 ✅ |
| `speed__move_speed_atr_6` | 1.12 ✅ |
| `impulse__wick_exhaustion_dn` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.02485, top_mi=0.1396, max_vif=4.50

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

![joint_prediction_proxy_ppx_uncertainty_96](plots/joint_prediction_proxy_ppx_uncertainty_96.png)

![joint_strategy_metrics_ret_kurt_168](plots/joint_strategy_metrics_ret_kurt_168.png)
