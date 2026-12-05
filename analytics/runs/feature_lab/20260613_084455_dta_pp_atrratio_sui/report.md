# Feature Lab: dta_pp_atrratio_sui

**Target:** `atr_ratio` {'atr_period': 14, 'horizon': 24}
**Pair:** `SUI/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **449**
- After quality filter: **439**
- After correlation prune: **314**
- After MI top-N: **50**
- After permutation importance: **17**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volatility__gk_vol_10` | 0.03507 | 0.2492 |
| 2 | `time__hours_to_friday_8utc` | 0.03053 | 0.1928 |
| 3 | `levels__dist_round_c` | 0.02930 | 0.0783 |
| 4 | `volatility__atr_ratio_200` | 0.02831 | 0.1822 |
| 5 | `returns__ret_lag_13` | 0.02374 | 0.1067 |
| 6 | `levels__dist_roll120h` | 0.01576 | 0.0893 |
| 7 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.01544 | 0.1771 |
| 8 | `regime__vol_regime` | 0.01502 | 0.1173 |
| 9 | `volatility__realized_vol_30` | 0.01400 | 0.1600 |
| 10 | `multi_timeframe__4h_atr_pct` | 0.01273 | 0.1031 |
| 11 | `sequence_patterns__range_expansion_10_50` | 0.00996 | 0.1171 |
| 12 | `swing_position__dist_to_high_240` | 0.00942 | 0.0760 |
| 13 | `smart_money__fvg_bear_resist_dist` | 0.00694 | 0.0659 |
| 14 | `time__is_sunday` | 0.00546 | 0.0955 |
| 15 | `strategy_metrics__ret_kurt_24` | 0.00505 | 0.1154 |
| 16 | `trend__macd_hist` | 0.00295 | 0.0921 |
| 17 | `strategy_metrics__vov_24` | 0.00243 | 0.0723 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility__atr_ratio_200` | 8.73 ⚠️ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 6.63 ⚠️ |
| `volatility__realized_vol_30` | 5.93 ⚠️ |
| `multi_timeframe__4h_atr_pct` | 4.80 ✅ |
| `sequence_patterns__range_expansion_10_50` | 3.41 ✅ |
| `regime__vol_regime` | 3.18 ✅ |
| `volatility__gk_vol_10` | 3.12 ✅ |
| `swing_position__dist_to_high_240` | 3.05 ✅ |
| `levels__dist_roll120h` | 2.98 ✅ |
| `strategy_metrics__vov_24` | 2.28 ✅ |
| `smart_money__fvg_bear_resist_dist` | 1.56 ✅ |
| `trend__macd_hist` | 1.39 ✅ |
| `strategy_metrics__ret_kurt_24` | 1.33 ✅ |
| `time__is_sunday` | 1.29 ✅ |
| `time__hours_to_friday_8utc` | 1.15 ✅ |
| `levels__dist_round_c` | 1.13 ✅ |
| `returns__ret_lag_13` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=17, top_perm=0.03507, top_mi=0.2492, max_vif=8.73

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

![joint_time_hours_to_friday_8utc](plots/joint_time_hours_to_friday_8utc.png)

![joint_volatility_gk_vol_10](plots/joint_volatility_gk_vol_10.png)
