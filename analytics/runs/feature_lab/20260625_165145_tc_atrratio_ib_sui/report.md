# Feature Lab: tc_atrratio_ib_sui

**Target:** `atr_ratio` {'atr_period': 14, 'horizon': 24}
**Pair:** `SUI/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **440**
- After correlation prune: **309**
- After MI top-N: **50**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `impulse__atr_pct_5` | 0.32541 | 0.1064 |
| 2 | `time__hours_to_friday_8utc` | 0.23948 | 0.1788 |
| 3 | `levels__dist_roll120h` | 0.11841 | 0.0865 |
| 4 | `volatility__gk_vol_10` | 0.09749 | 0.1348 |
| 5 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.05335 | 0.0891 |
| 6 | `prediction_proxy__ppx_momentum_24` | 0.03832 | 0.0423 |
| 7 | `strategy_metrics__kelly_168` | 0.03499 | 0.0451 |
| 8 | `momentum__cci_28` | 0.00845 | 0.0780 |
| 9 | `volatility__realized_vol_30` | 0.00799 | 0.2055 |
| 10 | `returns__autocorr_1_50` | 0.00769 | 0.1283 |
| 11 | `prediction_proxy__ppx_uncertainty_96` | 0.00717 | 0.0605 |
| 12 | `strategy_metrics__max_dd_168` | 0.00680 | 0.0525 |
| 13 | `swing_position__dist_to_low_240` | 0.00575 | 0.1063 |
| 14 | `momentum__cci_14` | 0.00514 | 0.0942 |
| 15 | `strategy_metrics__calmar_72` | 0.00512 | 0.0566 |
| 16 | `prediction_proxy__ppx_consensus_48` | 0.00456 | 0.0761 |
| 17 | `multi_timeframe__4h_atr_pct` | 0.00430 | 0.0670 |
| 18 | `volatility__bb_width_50` | 0.00422 | 0.0525 |
| 19 | `volatility__realized_vol_60` | 0.00376 | 0.1286 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `impulse__atr_pct_5` | 4.96 ✅ |
| `multi_timeframe__4h_atr_pct` | 4.50 ✅ |
| `volatility__realized_vol_30` | 3.98 ✅ |
| `volatility__realized_vol_60` | 3.14 ✅ |
| `strategy_metrics__max_dd_168` | 3.04 ✅ |
| `strategy_metrics__kelly_168` | 2.82 ✅ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 2.80 ✅ |
| `volatility__bb_width_50` | 2.50 ✅ |
| `momentum__cci_28` | 2.26 ✅ |
| `levels__dist_roll120h` | 2.17 ✅ |
| `strategy_metrics__calmar_72` | 2.14 ✅ |
| `prediction_proxy__ppx_consensus_48` | 2.09 ✅ |
| `volatility__gk_vol_10` | 1.92 ✅ |
| `momentum__cci_14` | 1.89 ✅ |
| `swing_position__dist_to_low_240` | 1.62 ✅ |
| `prediction_proxy__ppx_uncertainty_96` | 1.33 ✅ |
| `returns__autocorr_1_50` | 1.16 ✅ |
| `time__hours_to_friday_8utc` | 1.10 ✅ |
| `prediction_proxy__ppx_momentum_24` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.32541, top_mi=0.2055, max_vif=4.96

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

![joint_impulse_atr_pct_5](plots/joint_impulse_atr_pct_5.png)

![joint_levels_dist_roll120h](plots/joint_levels_dist_roll120h.png)

![joint_time_hours_to_friday_8utc](plots/joint_time_hours_to_friday_8utc.png)
