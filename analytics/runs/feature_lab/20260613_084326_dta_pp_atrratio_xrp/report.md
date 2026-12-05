# Feature Lab: dta_pp_atrratio_xrp

**Target:** `atr_ratio` {'atr_period': 14, 'horizon': 24}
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
| 1 | `time__is_sunday` | 0.08644 | 0.0886 |
| 2 | `strategy_metrics__vov_72` | 0.05342 | 0.1102 |
| 3 | `levels__dist_round_c` | 0.02714 | 0.1265 |
| 4 | `time__hours_to_friday_8utc` | 0.02229 | 0.2714 |
| 5 | `levels__dist_roll120h` | 0.01826 | 0.0929 |
| 6 | `prediction_proxy__ppx_uncertainty_48` | 0.01349 | 0.0932 |
| 7 | `volatility__atr_ratio_200` | 0.01307 | 0.2160 |
| 8 | `swing_position__dist_to_low_120` | 0.01113 | 0.0722 |
| 9 | `strategy_metrics__max_dd_24` | 0.01107 | 0.1279 |
| 10 | `macd_extended__hist_energy_20` | 0.00950 | 0.1334 |
| 11 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00924 | 0.1858 |
| 12 | `swing_position__dist_to_high_240` | 0.00920 | 0.1012 |
| 13 | `volatility__realized_vol_30` | 0.00822 | 0.1819 |
| 14 | `impulse__range_expansion` | 0.00713 | 0.0897 |
| 15 | `levels__dist_pmh` | 0.00610 | 0.1781 |
| 16 | `volatility__bb_width_50` | 0.00554 | 0.0986 |
| 17 | `time__dow_sin` | 0.00512 | 0.2079 |
| 18 | `strategy_metrics__vov_24` | 0.00397 | 0.0761 |
| 19 | `microstructure__cvd_change_20` | 0.00377 | 0.0734 |
| 20 | `prediction_proxy__ppx_momentum_96` | 0.00370 | 0.0888 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility__bb_width_50` | 8.19 ⚠️ |
| `volatility__realized_vol_30` | 6.70 ⚠️ |
| `macd_extended__hist_energy_20` | 5.38 ⚠️ |
| `volatility__atr_ratio_200` | 5.15 ⚠️ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 5.03 ⚠️ |
| `strategy_metrics__max_dd_24` | 3.89 ✅ |
| `swing_position__dist_to_high_240` | 3.03 ✅ |
| `levels__dist_roll120h` | 2.82 ✅ |
| `time__dow_sin` | 2.47 ✅ |
| `strategy_metrics__vov_24` | 2.43 ✅ |
| `time__hours_to_friday_8utc` | 1.90 ✅ |
| `strategy_metrics__vov_72` | 1.90 ✅ |
| `prediction_proxy__ppx_uncertainty_48` | 1.82 ✅ |
| `levels__dist_pmh` | 1.67 ✅ |
| `prediction_proxy__ppx_momentum_96` | 1.63 ✅ |
| `microstructure__cvd_change_20` | 1.59 ✅ |
| `time__is_sunday` | 1.45 ✅ |
| `swing_position__dist_to_low_120` | 1.36 ✅ |
| `impulse__range_expansion` | 1.16 ✅ |
| `levels__dist_round_c` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.08644, top_mi=0.2714, max_vif=8.19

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

![joint_levels_dist_round_c](plots/joint_levels_dist_round_c.png)

![joint_strategy_metrics_vov_72](plots/joint_strategy_metrics_vov_72.png)

![joint_time_is_sunday](plots/joint_time_is_sunday.png)
