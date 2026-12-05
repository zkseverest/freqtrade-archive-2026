# Feature Lab: tc_atrratio_aave

**Target:** `atr_ratio` {'atr_period': 14, 'horizon': 24}
**Pair:** `AAVE/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **439**
- After correlation prune: **316**
- After MI top-N: **50**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time__is_sunday` | 0.10075 | 0.0735 |
| 2 | `time__hours_to_friday_8utc` | 0.04276 | 0.2342 |
| 3 | `volatility__gk_vol_30` | 0.02876 | 0.1355 |
| 4 | `volatility__gk_vol_10` | 0.02075 | 0.1486 |
| 5 | `volume__vol_ratio_20` | 0.01915 | 0.0742 |
| 6 | `strategy_metrics__vov_168` | 0.01885 | 0.1285 |
| 7 | `sequence_patterns__range_expansion_10_50` | 0.01489 | 0.1379 |
| 8 | `ichimoku__price_to_cloud_bot` | 0.01359 | 0.0781 |
| 9 | `strategy_metrics__ret_skew_168` | 0.01337 | 0.0985 |
| 10 | `levels__dist_pml` | 0.01146 | 0.1697 |
| 11 | `volatility__realized_vol_10` | 0.01136 | 0.1693 |
| 12 | `volatility__realized_vol_30` | 0.00900 | 0.0963 |
| 13 | `impulse__mom_atr_2` | 0.00886 | 0.0796 |
| 14 | `volatility__bb_width_20` | 0.00560 | 0.0925 |
| 15 | `strategy_metrics__max_dd_24` | 0.00554 | 0.1968 |
| 16 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00538 | 0.1997 |
| 17 | `volume__cmf_50` | 0.00492 | 0.0823 |
| 18 | `volatility__realized_vol_60` | 0.00461 | 0.1219 |
| 19 | `momentum__cci_21` | 0.00422 | 0.0768 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility__realized_vol_30` | 5.01 ⚠️ |
| `volatility__realized_vol_10` | 3.79 ✅ |
| `volatility__bb_width_20` | 3.75 ✅ |
| `strategy_metrics__max_dd_24` | 3.75 ✅ |
| `volatility__realized_vol_60` | 3.48 ✅ |
| `volatility__gk_vol_10` | 3.32 ✅ |
| `volatility__gk_vol_30` | 3.10 ✅ |
| `momentum__cci_21` | 2.42 ✅ |
| `sequence_patterns__range_expansion_10_50` | 2.26 ✅ |
| `ichimoku__price_to_cloud_bot` | 2.23 ✅ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 1.99 ✅ |
| `volume__cmf_50` | 1.81 ✅ |
| `strategy_metrics__vov_168` | 1.43 ✅ |
| `levels__dist_pml` | 1.36 ✅ |
| `time__is_sunday` | 1.21 ✅ |
| `strategy_metrics__ret_skew_168` | 1.14 ✅ |
| `time__hours_to_friday_8utc` | 1.12 ✅ |
| `volume__vol_ratio_20` | 1.09 ✅ |
| `impulse__mom_atr_2` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.10075, top_mi=0.2342, max_vif=5.01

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

![joint_time_hours_to_friday_8utc](plots/joint_time_hours_to_friday_8utc.png)

![joint_time_is_sunday](plots/joint_time_is_sunday.png)

![joint_volatility_gk_vol_30](plots/joint_volatility_gk_vol_30.png)
