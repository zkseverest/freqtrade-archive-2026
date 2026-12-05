# Feature Lab: tc_signflip_xrp

**Target:** `sign_flip_rate` {'horizon': 24}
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
| 1 | `prediction_proxy__ppx_uncertainty_96` | 0.03427 | 0.1256 |
| 2 | `strategy_metrics__calmar_168` | 0.02288 | 0.0681 |
| 3 | `prediction_proxy__ppx_consensus_96` | 0.02054 | 0.0909 |
| 4 | `strategy_metrics__ret_kurt_72` | 0.01920 | 0.0966 |
| 5 | `returns__ret_lag_13` | 0.01729 | 0.1034 |
| 6 | `volume__obv` | 0.01189 | 0.0689 |
| 7 | `swing_position__dist_to_low_120` | 0.01117 | 0.0804 |
| 8 | `smart_money__fvg_bull_count_50` | 0.00945 | 0.0727 |
| 9 | `multi_timeframe__4h_price_vs_ema200` | 0.00808 | 0.0821 |
| 10 | `microstructure__cvd_change_50` | 0.00711 | 0.0871 |
| 11 | `speed__move_speed_atr_12` | 0.00544 | 0.0842 |
| 12 | `macd_extended__price_macd_corr_20` | 0.00519 | 0.0742 |
| 13 | `divergence__div_corr_rsi14_20` | 0.00481 | 0.0815 |
| 14 | `returns__logret_lag_3` | 0.00442 | 0.1065 |
| 15 | `prediction_proxy__ppx_flip_rate_24` | 0.00426 | 0.0781 |
| 16 | `prediction_proxy__ppx_momentum_96` | 0.00345 | 0.0702 |
| 17 | `trend__dmn_14` | 0.00337 | 0.0821 |
| 18 | `swing_position__dist_to_low_240` | 0.00227 | 0.0694 |
| 19 | `sequence_patterns__trend_structure_5` | 0.00218 | 0.0960 |
| 20 | `strategy_metrics__win_rate_72` | 0.00173 | 0.0675 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `strategy_metrics__calmar_168` | 3.71 ✅ |
| `multi_timeframe__4h_price_vs_ema200` | 3.41 ✅ |
| `trend__dmn_14` | 3.24 ✅ |
| `prediction_proxy__ppx_consensus_96` | 3.04 ✅ |
| `microstructure__cvd_change_50` | 2.41 ✅ |
| `prediction_proxy__ppx_momentum_96` | 2.09 ✅ |
| `swing_position__dist_to_low_120` | 2.04 ✅ |
| `strategy_metrics__win_rate_72` | 2.04 ✅ |
| `smart_money__fvg_bull_count_50` | 1.96 ✅ |
| `swing_position__dist_to_low_240` | 1.91 ✅ |
| `volume__obv` | 1.85 ✅ |
| `prediction_proxy__ppx_flip_rate_24` | 1.57 ✅ |
| `divergence__div_corr_rsi14_20` | 1.48 ✅ |
| `macd_extended__price_macd_corr_20` | 1.47 ✅ |
| `sequence_patterns__trend_structure_5` | 1.32 ✅ |
| `speed__move_speed_atr_12` | 1.27 ✅ |
| `prediction_proxy__ppx_uncertainty_96` | 1.26 ✅ |
| `returns__logret_lag_3` | 1.25 ✅ |
| `strategy_metrics__ret_kurt_72` | 1.16 ✅ |
| `returns__ret_lag_13` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.03427, top_mi=0.1256, max_vif=3.71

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

![joint_prediction_proxy_ppx_consensus_96](plots/joint_prediction_proxy_ppx_consensus_96.png)

![joint_prediction_proxy_ppx_uncertainty_96](plots/joint_prediction_proxy_ppx_uncertainty_96.png)

![joint_strategy_metrics_calmar_168](plots/joint_strategy_metrics_calmar_168.png)
