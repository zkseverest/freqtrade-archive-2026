# Feature Lab: tc_trajshort_xrp

**Target:** `price_trajectory` {'mode': 'slope', 'normalize': True, 'points': [8, 16, 24]}
**Pair:** `XRP/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **439**
- After correlation prune: **317**
- After MI top-N: **50**
- After permutation importance: **15**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `prediction_proxy__ppx_uncertainty_96` | 0.05028 | 0.0620 |
| 2 | `multi_timeframe__1d_trend` | 0.02886 | 0.0671 |
| 3 | `trend__dmn_14` | 0.01978 | 0.0797 |
| 4 | `impulse__rsi_3` | 0.01841 | 0.0701 |
| 5 | `strategy_metrics__tail_ratio_168` | 0.00889 | 0.0531 |
| 6 | `impulse__body_expansion_3` | 0.00826 | 0.0982 |
| 7 | `impulse__roc_3` | 0.00724 | 0.0651 |
| 8 | `strategy_metrics__ret_kurt_168` | 0.00435 | 0.0474 |
| 9 | `levels__dist_pmh` | 0.00312 | 0.0692 |
| 10 | `macd_extended__hist_energy_20` | 0.00175 | 0.0673 |
| 11 | `impulse__accel_3` | 0.00159 | 0.0690 |
| 12 | `time__hours_to_friday_8utc` | 0.00094 | 0.0785 |
| 13 | `multi_timeframe__4h_adx` | 0.00087 | 0.0936 |
| 14 | `volatility__atr_ratio_200` | 0.00084 | 0.0919 |
| 15 | `ichimoku__tk_spread` | 0.00057 | 0.0778 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `levels__dist_pmh` | 4.10 ✅ |
| `impulse__roc_3` | 3.99 ✅ |
| `multi_timeframe__1d_trend` | 3.39 ✅ |
| `trend__dmn_14` | 2.75 ✅ |
| `volatility__atr_ratio_200` | 2.46 ✅ |
| `impulse__accel_3` | 2.37 ✅ |
| `ichimoku__tk_spread` | 2.01 ✅ |
| `macd_extended__hist_energy_20` | 1.99 ✅ |
| `impulse__rsi_3` | 1.99 ✅ |
| `multi_timeframe__4h_adx` | 1.87 ✅ |
| `prediction_proxy__ppx_uncertainty_96` | 1.34 ✅ |
| `strategy_metrics__tail_ratio_168` | 1.25 ✅ |
| `strategy_metrics__ret_kurt_168` | 1.13 ✅ |
| `impulse__body_expansion_3` | 1.05 ✅ |
| `time__hours_to_friday_8utc` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=15, top_perm=0.05028, top_mi=0.0982, max_vif=4.10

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

![joint_multi_timeframe_1d_trend](plots/joint_multi_timeframe_1d_trend.png)

![joint_prediction_proxy_ppx_uncertainty_96](plots/joint_prediction_proxy_ppx_uncertainty_96.png)

![joint_trend_dmn_14](plots/joint_trend_dmn_14.png)
