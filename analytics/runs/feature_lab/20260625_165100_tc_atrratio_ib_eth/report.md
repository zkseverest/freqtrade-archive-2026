# Feature Lab: tc_atrratio_ib_eth

**Target:** `atr_ratio` {'atr_period': 14, 'horizon': 24}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **440**
- After correlation prune: **305**
- After MI top-N: **50**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time__hours_to_friday_8utc` | 0.12090 | 0.2393 |
| 2 | `trend__adx_28` | 0.03122 | 0.1133 |
| 3 | `momentum__cci_14` | 0.02750 | 0.0999 |
| 4 | `strategy_metrics__vov_24` | 0.02284 | 0.0895 |
| 5 | `impulse__atr_pct_5` | 0.02253 | 0.1111 |
| 6 | `time__dow_cos` | 0.01767 | 0.1199 |
| 7 | `regime__vol_regime` | 0.01417 | 0.0866 |
| 8 | `swing_position__dist_to_high_240` | 0.01394 | 0.1182 |
| 9 | `time__is_sunday` | 0.01118 | 0.0804 |
| 10 | `strategy_metrics__ret_kurt_24` | 0.01017 | 0.1077 |
| 11 | `volatility__realized_vol_10` | 0.00826 | 0.1198 |
| 12 | `levels__dist_pml` | 0.00678 | 0.1095 |
| 13 | `impulse__range_velocity` | 0.00677 | 0.1034 |
| 14 | `returns__autocorr_1_20` | 0.00528 | 0.0545 |
| 15 | `returns__ret_lag_13` | 0.00343 | 0.0801 |
| 16 | `trend__adx_14` | 0.00340 | 0.0657 |
| 17 | `momentum__cci_21` | 0.00329 | 0.0666 |
| 18 | `strategy_metrics__win_rate_24` | 0.00302 | 0.0583 |
| 19 | `smart_money__bos_high_dist_10` | 0.00293 | 0.0549 |
| 20 | `time__dow_sin` | 0.00282 | 0.1775 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `momentum__cci_14` | 4.45 ✅ |
| `momentum__cci_21` | 4.31 ✅ |
| `volatility__realized_vol_10` | 3.49 ✅ |
| `time__dow_sin` | 3.08 ✅ |
| `trend__adx_14` | 3.01 ✅ |
| `trend__adx_28` | 2.74 ✅ |
| `time__hours_to_friday_8utc` | 2.46 ✅ |
| `impulse__atr_pct_5` | 2.12 ✅ |
| `regime__vol_regime` | 1.89 ✅ |
| `time__is_sunday` | 1.72 ✅ |
| `swing_position__dist_to_high_240` | 1.60 ✅ |
| `time__dow_cos` | 1.46 ✅ |
| `smart_money__bos_high_dist_10` | 1.27 ✅ |
| `strategy_metrics__vov_24` | 1.25 ✅ |
| `strategy_metrics__ret_kurt_24` | 1.24 ✅ |
| `strategy_metrics__win_rate_24` | 1.24 ✅ |
| `returns__autocorr_1_20` | 1.22 ✅ |
| `levels__dist_pml` | 1.19 ✅ |
| `impulse__range_velocity` | 1.07 ✅ |
| `returns__ret_lag_13` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.12090, top_mi=0.2393, max_vif=4.45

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

![joint_momentum_cci_14](plots/joint_momentum_cci_14.png)

![joint_time_hours_to_friday_8utc](plots/joint_time_hours_to_friday_8utc.png)

![joint_trend_adx_28](plots/joint_trend_adx_28.png)
