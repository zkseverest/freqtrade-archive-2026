# Feature Lab: tc_atrratio_ib_xrp

**Target:** `atr_ratio` {'atr_period': 14, 'horizon': 24}
**Pair:** `XRP/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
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
| 1 | `time__hours_to_friday_8utc` | 0.04557 | 0.1862 |
| 2 | `strategy_metrics__vov_72` | 0.04209 | 0.0763 |
| 3 | `momentum__cci_28` | 0.02763 | 0.0941 |
| 4 | `swing_position__dist_to_high_240` | 0.02116 | 0.0859 |
| 5 | `volatility__atr_ratio_200` | 0.01881 | 0.1304 |
| 6 | `time__is_sunday` | 0.01743 | 0.0646 |
| 7 | `impulse__vol_roc_3` | 0.01488 | 0.0918 |
| 8 | `volatility__gk_vol_30` | 0.01406 | 0.1292 |
| 9 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00992 | 0.1183 |
| 10 | `time__is_europe` | 0.00826 | 0.0594 |
| 11 | `prediction_proxy__ppx_uncertainty_24` | 0.00781 | 0.1094 |
| 12 | `impulse__accel_5` | 0.00601 | 0.0707 |
| 13 | `prediction_proxy__ppx_flip_rate_24` | 0.00528 | 0.0878 |
| 14 | `volatility__gk_vol_10` | 0.00511 | 0.1355 |
| 15 | `momentum__roc_10` | 0.00479 | 0.0703 |
| 16 | `trend__adx_28` | 0.00341 | 0.0633 |
| 17 | `momentum__cci_14` | 0.00221 | 0.1146 |
| 18 | `returns__cum_ret_50` | 0.00189 | 0.0720 |
| 19 | `regime__hurst_50` | 0.00106 | 0.0570 |
| 20 | `impulse__stoch_fast_k5` | 0.00059 | 0.0563 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__1d_vs_1h_atr_ratio` | 4.77 ✅ |
| `volatility__atr_ratio_200` | 3.68 ✅ |
| `volatility__gk_vol_10` | 3.52 ✅ |
| `volatility__gk_vol_30` | 3.26 ✅ |
| `momentum__cci_28` | 2.67 ✅ |
| `impulse__stoch_fast_k5` | 2.12 ✅ |
| `momentum__cci_14` | 2.10 ✅ |
| `momentum__roc_10` | 1.95 ✅ |
| `trend__adx_28` | 1.76 ✅ |
| `returns__cum_ret_50` | 1.66 ✅ |
| `impulse__accel_5` | 1.65 ✅ |
| `swing_position__dist_to_high_240` | 1.57 ✅ |
| `time__is_sunday` | 1.31 ✅ |
| `strategy_metrics__vov_72` | 1.30 ✅ |
| `prediction_proxy__ppx_flip_rate_24` | 1.29 ✅ |
| `prediction_proxy__ppx_uncertainty_24` | 1.28 ✅ |
| `time__hours_to_friday_8utc` | 1.25 ✅ |
| `impulse__vol_roc_3` | 1.10 ✅ |
| `regime__hurst_50` | 1.09 ✅ |
| `time__is_europe` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.04557, top_mi=0.1862, max_vif=4.77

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

![joint_momentum_cci_28](plots/joint_momentum_cci_28.png)

![joint_strategy_metrics_vov_72](plots/joint_strategy_metrics_vov_72.png)

![joint_time_hours_to_friday_8utc](plots/joint_time_hours_to_friday_8utc.png)
