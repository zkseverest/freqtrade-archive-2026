# Feature Lab: dt_pp_absret_xrp

**Target:** `abs_return` {'horizon': 24, 'atr_period': 14}
**Pair:** `XRP/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **439**
- After correlation prune: **317**
- After MI top-N: **50**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `swing_position__dist_to_high_240` | 0.23587 | 0.0508 |
| 2 | `volume__cmf_50` | 0.10425 | 0.0895 |
| 3 | `levels__dist_round_c` | 0.02778 | 0.0672 |
| 4 | `time__hours_to_friday_8utc` | 0.02703 | 0.1200 |
| 5 | `levels__dist_pml` | 0.02318 | 0.0534 |
| 6 | `multi_timeframe__1d_trend` | 0.01102 | 0.0587 |
| 7 | `volatility__realized_vol_30` | 0.01046 | 0.0605 |
| 8 | `prediction_proxy__ppx_flip_rate_96` | 0.00981 | 0.1051 |
| 9 | `momentum__cci_28` | 0.00846 | 0.0881 |
| 10 | `impulse__vol_roc_3` | 0.00826 | 0.0581 |
| 11 | `volatility__atr_ratio_200` | 0.00745 | 0.0680 |
| 12 | `impulse__rsi_3` | 0.00699 | 0.0645 |
| 13 | `strategy_metrics__ret_kurt_168` | 0.00582 | 0.0531 |
| 14 | `strategy_metrics__tail_ratio_72` | 0.00477 | 0.0487 |
| 15 | `trend__macd_hist` | 0.00453 | 0.0721 |
| 16 | `momentum__roc_10` | 0.00385 | 0.0552 |
| 17 | `momentum__cci_14` | 0.00375 | 0.0548 |
| 18 | `strategy_metrics__tail_ratio_168` | 0.00347 | 0.0805 |
| 19 | `strategy_metrics__vov_72` | 0.00275 | 0.0589 |
| 20 | `microstructure__upper_wick_ratio` | 0.00197 | 0.0530 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `momentum__roc_10` | 5.27 ⚠️ |
| `trend__macd_hist` | 4.08 ✅ |
| `volatility__realized_vol_30` | 3.15 ✅ |
| `volatility__atr_ratio_200` | 2.93 ✅ |
| `momentum__cci_28` | 2.26 ✅ |
| `strategy_metrics__vov_72` | 2.22 ✅ |
| `swing_position__dist_to_high_240` | 2.12 ✅ |
| `strategy_metrics__tail_ratio_168` | 1.90 ✅ |
| `momentum__cci_14` | 1.87 ✅ |
| `strategy_metrics__tail_ratio_72` | 1.84 ✅ |
| `multi_timeframe__1d_trend` | 1.65 ✅ |
| `impulse__rsi_3` | 1.59 ✅ |
| `strategy_metrics__ret_kurt_168` | 1.57 ✅ |
| `levels__dist_pml` | 1.49 ✅ |
| `volume__cmf_50` | 1.39 ✅ |
| `prediction_proxy__ppx_flip_rate_96` | 1.17 ✅ |
| `levels__dist_round_c` | 1.17 ✅ |
| `microstructure__upper_wick_ratio` | 1.14 ✅ |
| `time__hours_to_friday_8utc` | 1.10 ✅ |
| `impulse__vol_roc_3` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.23587, top_mi=0.1200, max_vif=5.27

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

![joint_swing_position_dist_to_high_240](plots/joint_swing_position_dist_to_high_240.png)

![joint_volume_cmf_50](plots/joint_volume_cmf_50.png)
