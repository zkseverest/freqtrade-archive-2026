# Feature Lab: tc_regimepers_eth

**Target:** `regime_persistence` {'ema_fast': 50, 'ema_slow': 200, 'horizon': 24}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **440**
- After correlation prune: **313**
- After MI top-N: **50**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `swing_position__swing_pos_240` | 0.09197 | 0.1074 |
| 2 | `multi_timeframe__4h_adx` | 0.04077 | 0.0935 |
| 3 | `regime__ret_kurt_50` | 0.02114 | 0.0670 |
| 4 | `multi_timeframe__4h_atr_pct` | 0.01657 | 0.0888 |
| 5 | `levels__dist_round_c` | 0.01478 | 0.0856 |
| 6 | `strategy_metrics__ret_skew_168` | 0.01478 | 0.0685 |
| 7 | `strategy_metrics__calmar_72` | 0.01356 | 0.0621 |
| 8 | `multi_timeframe__4h_price_vs_ema200` | 0.01298 | 0.1040 |
| 9 | `strategy_metrics__calmar_168` | 0.01271 | 0.0859 |
| 10 | `prediction_proxy__ppx_uncertainty_48` | 0.01007 | 0.0645 |
| 11 | `multi_timeframe__1d_atr_pct` | 0.00781 | 0.0796 |
| 12 | `volatility__realized_vol_30` | 0.00750 | 0.0589 |
| 13 | `trend__adx_28` | 0.00659 | 0.0816 |
| 14 | `divergence__div_corr_rsi14_20` | 0.00607 | 0.0650 |
| 15 | `swing_position__swing_pos_120` | 0.00459 | 0.0764 |
| 16 | `levels__dist_pwl` | 0.00376 | 0.0666 |
| 17 | `volume__obv_change_50` | 0.00361 | 0.0812 |
| 18 | `prediction_proxy__ppx_flip_rate_96` | 0.00335 | 0.0670 |
| 19 | `strategy_metrics__kelly_168` | 0.00289 | 0.0750 |
| 20 | `strategy_metrics__ret_skew_72` | 0.00257 | 0.0655 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__4h_atr_pct` | 8.68 ⚠️ |
| `swing_position__swing_pos_240` | 8.24 ⚠️ |
| `multi_timeframe__1d_atr_pct` | 7.68 ⚠️ |
| `multi_timeframe__4h_price_vs_ema200` | 6.44 ⚠️ |
| `strategy_metrics__kelly_168` | 5.93 ⚠️ |
| `strategy_metrics__calmar_168` | 5.60 ⚠️ |
| `volatility__realized_vol_30` | 4.67 ✅ |
| `swing_position__swing_pos_120` | 4.34 ✅ |
| `strategy_metrics__calmar_72` | 4.02 ✅ |
| `trend__adx_28` | 3.29 ✅ |
| `multi_timeframe__4h_adx` | 3.12 ✅ |
| `levels__dist_pwl` | 3.12 ✅ |
| `strategy_metrics__ret_skew_72` | 2.13 ✅ |
| `strategy_metrics__ret_skew_168` | 2.05 ✅ |
| `prediction_proxy__ppx_uncertainty_48` | 1.73 ✅ |
| `divergence__div_corr_rsi14_20` | 1.55 ✅ |
| `volume__obv_change_50` | 1.43 ✅ |
| `prediction_proxy__ppx_flip_rate_96` | 1.27 ✅ |
| `regime__ret_kurt_50` | 1.18 ✅ |
| `levels__dist_round_c` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.09197, top_mi=0.1074, max_vif=8.68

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

![joint_regime_ret_kurt_50](plots/joint_regime_ret_kurt_50.png)

![joint_swing_position_swing_pos_240](plots/joint_swing_position_swing_pos_240.png)
