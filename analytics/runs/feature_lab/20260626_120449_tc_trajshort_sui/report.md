# Feature Lab: tc_trajshort_sui

**Target:** `price_trajectory` {'mode': 'slope', 'normalize': True, 'points': [8, 16, 24]}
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
| 1 | `levels__dist_pml` | 0.06113 | 0.1006 |
| 2 | `momentum__cci_21` | 0.03994 | 0.0691 |
| 3 | `prediction_proxy__ppx_flip_rate_96` | 0.02982 | 0.0561 |
| 4 | `prediction_proxy__ppx_momentum_96` | 0.02692 | 0.0718 |
| 5 | `multi_timeframe__4h_price_vs_ema200` | 0.02112 | 0.0640 |
| 6 | `strategy_metrics__tail_ratio_24` | 0.01467 | 0.0447 |
| 7 | `prediction_proxy__ppx_uncertainty_48` | 0.01147 | 0.0453 |
| 8 | `divergence__div_corr_rsi14_10` | 0.00844 | 0.0603 |
| 9 | `microstructure__cvd_change_50` | 0.00812 | 0.0589 |
| 10 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00510 | 0.0886 |
| 11 | `volatility__atr_ratio_200` | 0.00418 | 0.0955 |
| 12 | `volatility__gk_vol_10` | 0.00283 | 0.1286 |
| 13 | `prediction_proxy__ppx_consensus_48` | 0.00262 | 0.0752 |
| 14 | `strategy_metrics__win_rate_72` | 0.00243 | 0.0688 |
| 15 | `returns__ret_lag_3` | 0.00131 | 0.0642 |
| 16 | `returns__cum_ret_50` | 0.00106 | 0.0645 |
| 17 | `smart_money__fvg_bear_count_50` | 0.00104 | 0.0476 |
| 18 | `time__dow_cos` | 0.00100 | 0.0485 |
| 19 | `impulse__ema5_slope` | 0.00057 | 0.0593 |
| 20 | `trend__macd_hist` | 0.00043 | 0.0445 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `microstructure__cvd_change_50` | 4.89 ✅ |
| `returns__cum_ret_50` | 3.54 ✅ |
| `prediction_proxy__ppx_consensus_48` | 2.30 ✅ |
| `strategy_metrics__win_rate_72` | 1.83 ✅ |
| `smart_money__fvg_bear_count_50` | 1.45 ✅ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 1.34 ✅ |
| `volatility__atr_ratio_200` | 1.29 ✅ |
| `multi_timeframe__4h_price_vs_ema200` | 1.24 ✅ |
| `prediction_proxy__ppx_momentum_96` | 1.15 ✅ |
| `divergence__div_corr_rsi14_10` | 1.12 ✅ |
| `strategy_metrics__tail_ratio_24` | 1.12 ✅ |
| `prediction_proxy__ppx_flip_rate_96` | 1.07 ✅ |
| `volatility__gk_vol_10` | 1.06 ✅ |
| `impulse__ema5_slope` | 1.04 ✅ |
| `levels__dist_pml` | 1.04 ✅ |
| `momentum__cci_21` | 1.02 ✅ |
| `prediction_proxy__ppx_uncertainty_48` | 1.02 ✅ |
| `returns__ret_lag_3` | 1.01 ✅ |
| `trend__macd_hist` | 1.01 ✅ |
| `time__dow_cos` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.06113, top_mi=0.1286, max_vif=4.89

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

![joint_levels_dist_pml](plots/joint_levels_dist_pml.png)

![joint_momentum_cci_21](plots/joint_momentum_cci_21.png)

![joint_prediction_proxy_ppx_flip_rate_96](plots/joint_prediction_proxy_ppx_flip_rate_96.png)
