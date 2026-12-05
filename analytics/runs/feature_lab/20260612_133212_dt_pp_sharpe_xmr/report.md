# Feature Lab: dt_pp_sharpe_xmr

**Target:** `forward_sharpe` {'horizon': 24}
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
| 1 | `strategy_metrics__vov_72` | 0.01659 | 0.0318 |
| 2 | `multi_timeframe__4h_atr_pct` | 0.01588 | 0.0344 |
| 3 | `trend__dmp_28` | 0.01053 | 0.0553 |
| 4 | `strategy_metrics__ret_skew_72` | 0.00874 | 0.0563 |
| 5 | `prediction_proxy__ppx_uncertainty_96` | 0.00661 | 0.0631 |
| 6 | `volume__eom_14` | 0.00438 | 0.0320 |
| 7 | `strategy_metrics__win_rate_72` | 0.00406 | 0.0502 |
| 8 | `impulse__roc_3` | 0.00405 | 0.0330 |
| 9 | `smart_money__ob_bear_age` | 0.00264 | 0.0451 |
| 10 | `time__hours_to_friday_8utc` | 0.00236 | 0.0741 |
| 11 | `prediction_proxy__ppx_momentum_48` | 0.00225 | 0.0450 |
| 12 | `time__month_sin` | 0.00204 | 0.0408 |
| 13 | `divergence__div_corr_rsi14_20` | 0.00185 | 0.0466 |
| 14 | `macd_extended__bars_since_hist_flip` | 0.00177 | 0.0343 |
| 15 | `volume__cmf_50` | 0.00162 | 0.0447 |
| 16 | `time__dow_sin` | 0.00149 | 0.0651 |
| 17 | `swing_position__swing_pos_48` | 0.00106 | 0.0663 |
| 18 | `microstructure__gap_filled` | 0.00052 | 0.0445 |
| 19 | `levels__cross_frac_l` | 0.00035 | 0.0364 |
| 20 | `impulse__vol_accel` | 0.00021 | 0.0542 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `swing_position__swing_pos_48` | 2.63 ✅ |
| `trend__dmp_28` | 2.00 ✅ |
| `volume__eom_14` | 1.97 ✅ |
| `time__dow_sin` | 1.96 ✅ |
| `time__hours_to_friday_8utc` | 1.94 ✅ |
| `prediction_proxy__ppx_momentum_48` | 1.87 ✅ |
| `multi_timeframe__4h_atr_pct` | 1.87 ✅ |
| `strategy_metrics__vov_72` | 1.73 ✅ |
| `volume__cmf_50` | 1.72 ✅ |
| `prediction_proxy__ppx_uncertainty_96` | 1.46 ✅ |
| `strategy_metrics__win_rate_72` | 1.46 ✅ |
| `divergence__div_corr_rsi14_20` | 1.46 ✅ |
| `strategy_metrics__ret_skew_72` | 1.39 ✅ |
| `impulse__roc_3` | 1.33 ✅ |
| `levels__cross_frac_l` | 1.15 ✅ |
| `macd_extended__bars_since_hist_flip` | 1.13 ✅ |
| `smart_money__ob_bear_age` | 1.09 ✅ |
| `time__month_sin` | 1.09 ✅ |
| `microstructure__gap_filled` | 1.04 ✅ |
| `impulse__vol_accel` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.01659, top_mi=0.0741, max_vif=2.63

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

![joint_strategy_metrics_vov_72](plots/joint_strategy_metrics_vov_72.png)

![joint_trend_dmp_28](plots/joint_trend_dmp_28.png)
