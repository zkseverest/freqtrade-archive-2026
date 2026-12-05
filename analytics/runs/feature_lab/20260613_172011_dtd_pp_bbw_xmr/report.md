# Feature Lab: dtd_pp_bbw_xmr

**Target:** `bb_width_change` {'bb_period': 20, 'bb_std': 2.0, 'horizon': 24}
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
| 1 | `momentum__cci_21` | 0.08372 | 0.2604 |
| 2 | `volatility__bb_width_50` | 0.02549 | 0.0753 |
| 3 | `volatility__bb_width_20` | 0.02539 | 0.2522 |
| 4 | `macd_extended__price_macd_corr_20` | 0.01705 | 0.1436 |
| 5 | `strategy_metrics__ret_skew_72` | 0.01325 | 0.0819 |
| 6 | `impulse__atr_spike_5_20` | 0.01009 | 0.0752 |
| 7 | `momentum__cci_14` | 0.00957 | 0.1183 |
| 8 | `levels__dist_pmh` | 0.00881 | 0.0947 |
| 9 | `volume__eom_14` | 0.00675 | 0.1065 |
| 10 | `prediction_proxy__ppx_consensus_12` | 0.00659 | 0.1333 |
| 11 | `prediction_proxy__ppx_flip_rate_12` | 0.00552 | 0.1554 |
| 12 | `macd_extended__hist_energy_20` | 0.00504 | 0.1286 |
| 13 | `levels__dist_pdl` | 0.00405 | 0.0883 |
| 14 | `strategy_metrics__win_rate_168` | 0.00364 | 0.0813 |
| 15 | `divergence__div_corr_macd_24` | 0.00353 | 0.0652 |
| 16 | `strategy_metrics__tail_ratio_168` | 0.00338 | 0.0842 |
| 17 | `strategy_metrics__tail_ratio_24` | 0.00319 | 0.0911 |
| 18 | `impulse__ema5_slope` | 0.00304 | 0.0766 |
| 19 | `divergence__div_corr_rsi14_10` | 0.00297 | 0.0609 |
| 20 | `swing_position__dist_to_high_240` | 0.00211 | 0.0691 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `momentum__cci_21` | 5.86 ⚠️ |
| `volatility__bb_width_50` | 4.64 ✅ |
| `volatility__bb_width_20` | 4.59 ✅ |
| `momentum__cci_14` | 4.36 ✅ |
| `macd_extended__price_macd_corr_20` | 4.26 ✅ |
| `divergence__div_corr_macd_24` | 3.72 ✅ |
| `macd_extended__hist_energy_20` | 3.42 ✅ |
| `prediction_proxy__ppx_consensus_12` | 2.96 ✅ |
| `levels__dist_pdl` | 2.71 ✅ |
| `volume__eom_14` | 2.55 ✅ |
| `strategy_metrics__tail_ratio_24` | 2.39 ✅ |
| `impulse__ema5_slope` | 2.30 ✅ |
| `swing_position__dist_to_high_240` | 2.00 ✅ |
| `impulse__atr_spike_5_20` | 1.92 ✅ |
| `prediction_proxy__ppx_flip_rate_12` | 1.83 ✅ |
| `strategy_metrics__win_rate_168` | 1.70 ✅ |
| `divergence__div_corr_rsi14_10` | 1.44 ✅ |
| `levels__dist_pmh` | 1.44 ✅ |
| `strategy_metrics__ret_skew_72` | 1.40 ✅ |
| `strategy_metrics__tail_ratio_168` | 1.29 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.08372, top_mi=0.2604, max_vif=5.86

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

![joint_momentum_cci_21](plots/joint_momentum_cci_21.png)

![joint_volatility_bb_width_20](plots/joint_volatility_bb_width_20.png)

![joint_volatility_bb_width_50](plots/joint_volatility_bb_width_50.png)
