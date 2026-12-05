# Feature Lab: tc_atrratio_eth

**Target:** `atr_ratio` {'atr_period': 14, 'horizon': 24}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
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
| 1 | `time__is_sunday` | 0.10340 | 0.1060 |
| 2 | `volatility__realized_vol_30` | 0.05806 | 0.1644 |
| 3 | `time__hours_to_friday_8utc` | 0.04475 | 0.2616 |
| 4 | `volume__obv` | 0.03274 | 0.0818 |
| 5 | `trend__adx_28` | 0.03062 | 0.0814 |
| 6 | `momentum__cci_14` | 0.02195 | 0.1264 |
| 7 | `smart_money__bos_low_dist_10` | 0.02068 | 0.0700 |
| 8 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.01769 | 0.0930 |
| 9 | `strategy_metrics__tail_ratio_72` | 0.01368 | 0.1043 |
| 10 | `momentum__cci_21` | 0.01362 | 0.1341 |
| 11 | `momentum__willr_28` | 0.01353 | 0.0813 |
| 12 | `volatility__bb_width_20` | 0.01236 | 0.1950 |
| 13 | `volatility__realized_vol_10` | 0.01176 | 0.0975 |
| 14 | `impulse__range_expansion` | 0.01157 | 0.0648 |
| 15 | `smart_money__fvg_bull_support_dist` | 0.01032 | 0.1093 |
| 16 | `momentum__cci_28` | 0.00876 | 0.1047 |
| 17 | `impulse__atr_pct_5` | 0.00827 | 0.1018 |
| 18 | `volatility__atr_ratio_200` | 0.00773 | 0.1171 |
| 19 | `strategy_metrics__ret_skew_72` | 0.00435 | 0.0997 |
| 20 | `swing_position__dist_to_low_8` | 0.00411 | 0.0853 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `momentum__cci_21` | 7.64 ⚠️ |
| `momentum__cci_28` | 4.41 ✅ |
| `momentum__cci_14` | 3.35 ✅ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 2.80 ✅ |
| `volatility__atr_ratio_200` | 2.32 ✅ |
| `volatility__bb_width_20` | 2.02 ✅ |
| `smart_money__fvg_bull_support_dist` | 1.90 ✅ |
| `smart_money__bos_low_dist_10` | 1.80 ✅ |
| `impulse__atr_pct_5` | 1.78 ✅ |
| `volatility__realized_vol_30` | 1.66 ✅ |
| `volatility__realized_vol_10` | 1.64 ✅ |
| `swing_position__dist_to_low_8` | 1.48 ✅ |
| `volume__obv` | 1.25 ✅ |
| `time__is_sunday` | 1.22 ✅ |
| `strategy_metrics__tail_ratio_72` | 1.19 ✅ |
| `trend__adx_28` | 1.13 ✅ |
| `strategy_metrics__ret_skew_72` | 1.08 ✅ |
| `time__hours_to_friday_8utc` | 1.06 ✅ |
| `momentum__willr_28` | 1.04 ✅ |
| `impulse__range_expansion` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.10340, top_mi=0.2616, max_vif=7.64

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

![joint_volatility_realized_vol_30](plots/joint_volatility_realized_vol_30.png)
