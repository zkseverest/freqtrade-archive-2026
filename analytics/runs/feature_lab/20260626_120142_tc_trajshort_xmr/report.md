# Feature Lab: tc_trajshort_xmr

**Target:** `price_trajectory` {'mode': 'slope', 'normalize': True, 'points': [8, 16, 24]}
**Pair:** `XMR/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **439**
- After correlation prune: **309**
- After MI top-N: **50**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `smart_money__ob_bear_dist` | 0.01291 | 0.0521 |
| 2 | `smart_money__eql_dist_50` | 0.01170 | 0.0506 |
| 3 | `time__hour_cos` | 0.00957 | 0.0671 |
| 4 | `strategy_metrics__ret_skew_168` | 0.00931 | 0.0526 |
| 5 | `impulse__range_velocity` | 0.00765 | 0.0433 |
| 6 | `strategy_metrics__max_dd_72` | 0.00731 | 0.0405 |
| 7 | `sequence_patterns__same_dir_count_8` | 0.00572 | 0.0872 |
| 8 | `levels__dist_round_f` | 0.00531 | 0.0477 |
| 9 | `divergence__div_corr_macd_24` | 0.00511 | 0.0392 |
| 10 | `volume__obv_change_50` | 0.00453 | 0.0469 |
| 11 | `prediction_proxy__ppx_flip_rate_12` | 0.00402 | 0.0684 |
| 12 | `sequence_patterns__dir_signature_4` | 0.00396 | 0.0489 |
| 13 | `microstructure__lower_wick_ratio` | 0.00364 | 0.0659 |
| 14 | `momentum__willr_28` | 0.00301 | 0.0436 |
| 15 | `strategy_metrics__win_rate_72` | 0.00289 | 0.0436 |
| 16 | `sequence_patterns__dir_signature_8` | 0.00267 | 0.0443 |
| 17 | `multi_timeframe__4h_rsi_14` | 0.00184 | 0.0509 |
| 18 | `swing_position__dist_to_high_240` | 0.00169 | 0.0590 |
| 19 | `sequence_patterns__bullish_share_8` | 0.00158 | 0.0540 |
| 20 | `sequence_patterns__range_expansion_10_50` | 0.00133 | 0.0603 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `sequence_patterns__bullish_share_8` | 3.87 ✅ |
| `multi_timeframe__4h_rsi_14` | 3.69 ✅ |
| `smart_money__eql_dist_50` | 3.05 ✅ |
| `sequence_patterns__dir_signature_8` | 2.66 ✅ |
| `momentum__willr_28` | 2.39 ✅ |
| `swing_position__dist_to_high_240` | 2.35 ✅ |
| `sequence_patterns__dir_signature_4` | 2.00 ✅ |
| `strategy_metrics__max_dd_72` | 1.86 ✅ |
| `strategy_metrics__win_rate_72` | 1.80 ✅ |
| `sequence_patterns__range_expansion_10_50` | 1.39 ✅ |
| `divergence__div_corr_macd_24` | 1.36 ✅ |
| `prediction_proxy__ppx_flip_rate_12` | 1.29 ✅ |
| `strategy_metrics__ret_skew_168` | 1.28 ✅ |
| `smart_money__ob_bear_dist` | 1.13 ✅ |
| `time__hour_cos` | 1.07 ✅ |
| `microstructure__lower_wick_ratio` | 1.05 ✅ |
| `impulse__range_velocity` | 1.05 ✅ |
| `levels__dist_round_f` | 1.04 ✅ |
| `volume__obv_change_50` | 1.04 ✅ |
| `sequence_patterns__same_dir_count_8` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.01291, top_mi=0.0872, max_vif=3.87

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

![joint_smart_money_eql_dist_50](plots/joint_smart_money_eql_dist_50.png)

![joint_smart_money_ob_bear_dist](plots/joint_smart_money_ob_bear_dist.png)

![joint_time_hour_cos](plots/joint_time_hour_cos.png)
