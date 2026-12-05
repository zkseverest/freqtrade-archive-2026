# Feature Lab: dt_pp_absret_xmr

**Target:** `abs_return` {'horizon': 24, 'atr_period': 14}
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
| 1 | `levels__dist_pdh` | 0.04087 | 0.0461 |
| 2 | `strategy_metrics__tail_ratio_24` | 0.01931 | 0.0485 |
| 3 | `time__dow_cos` | 0.01790 | 0.0745 |
| 4 | `volume__mfi_28` | 0.01685 | 0.0634 |
| 5 | `strategy_metrics__tail_ratio_72` | 0.01490 | 0.0787 |
| 6 | `volatility__bb_width_50` | 0.00966 | 0.0359 |
| 7 | `smart_money__ob_bear_age` | 0.00785 | 0.0296 |
| 8 | `volume__eom_14` | 0.00628 | 0.0397 |
| 9 | `strategy_metrics__calmar_24` | 0.00626 | 0.0306 |
| 10 | `strategy_metrics__vov_168` | 0.00537 | 0.0281 |
| 11 | `prediction_proxy__ppx_uncertainty_96` | 0.00466 | 0.0267 |
| 12 | `prediction_proxy__ppx_consensus_48` | 0.00465 | 0.0431 |
| 13 | `divergence__div_corr_rsi14_20` | 0.00330 | 0.0301 |
| 14 | `macd_extended__bars_since_macd_zero_cross` | 0.00324 | 0.0468 |
| 15 | `swing_position__dist_to_low_240` | 0.00309 | 0.0274 |
| 16 | `sequence_patterns__same_dir_count_3` | 0.00206 | 0.0531 |
| 17 | `sequence_patterns__inside_bar_density_20` | 0.00203 | 0.0251 |
| 18 | `prediction_proxy__ppx_momentum_48` | 0.00166 | 0.0249 |
| 19 | `strategy_metrics__ret_kurt_24` | 0.00141 | 0.0452 |
| 20 | `multi_timeframe__1d_atr_pct` | 0.00141 | 0.0482 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `strategy_metrics__calmar_24` | 5.21 ⚠️ |
| `strategy_metrics__tail_ratio_24` | 3.95 ✅ |
| `levels__dist_pdh` | 3.53 ✅ |
| `prediction_proxy__ppx_consensus_48` | 2.76 ✅ |
| `volume__mfi_28` | 2.37 ✅ |
| `prediction_proxy__ppx_momentum_48` | 2.15 ✅ |
| `volume__eom_14` | 2.10 ✅ |
| `volatility__bb_width_50` | 1.98 ✅ |
| `macd_extended__bars_since_macd_zero_cross` | 1.76 ✅ |
| `prediction_proxy__ppx_uncertainty_96` | 1.62 ✅ |
| `divergence__div_corr_rsi14_20` | 1.62 ✅ |
| `strategy_metrics__tail_ratio_72` | 1.58 ✅ |
| `swing_position__dist_to_low_240` | 1.57 ✅ |
| `multi_timeframe__1d_atr_pct` | 1.36 ✅ |
| `strategy_metrics__vov_168` | 1.28 ✅ |
| `strategy_metrics__ret_kurt_24` | 1.17 ✅ |
| `sequence_patterns__inside_bar_density_20` | 1.09 ✅ |
| `time__dow_cos` | 1.08 ✅ |
| `smart_money__ob_bear_age` | 1.08 ✅ |
| `sequence_patterns__same_dir_count_3` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.04087, top_mi=0.0787, max_vif=5.21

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

![joint_levels_dist_pdh](plots/joint_levels_dist_pdh.png)

![joint_strategy_metrics_tail_ratio_24](plots/joint_strategy_metrics_tail_ratio_24.png)

![joint_time_dow_cos](plots/joint_time_dow_cos.png)
