# Feature Lab: mp_20260523_122830_DOGE_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `DOGE/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **218**
- After correlation prune: **171**
- After MI top-N: **60**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `returns__logret_lag_5` | 0.03399 | 0.0985 |
| 2 | `momentum__cci_21` | 0.02892 | 0.0280 |
| 3 | `multi_timeframe__4h_atr_pct` | 0.01484 | 0.0456 |
| 4 | `volume__obv_change_10` | 0.01456 | 0.0763 |
| 5 | `time__dom_sin` | 0.00858 | 0.0327 |
| 6 | `ichimoku__cloud_thickness` | 0.00830 | 0.0471 |
| 7 | `volatility__atr_7` | 0.00603 | 0.0439 |
| 8 | `trend__dmp_28` | 0.00543 | 0.0753 |
| 9 | `ichimoku__price_vs_tenkan` | 0.00526 | 0.1085 |
| 10 | `momentum__stoch_d_9` | 0.00520 | 0.0524 |
| 11 | `sequence_patterns__range_expansion_5_20` | 0.00429 | 0.0439 |
| 12 | `microstructure__open_position` | 0.00372 | 0.0409 |
| 13 | `sequence_patterns__trend_structure_5` | 0.00370 | 0.0299 |
| 14 | `swing_position__dist_to_high_24` | 0.00327 | 0.0886 |
| 15 | `volume__vol_zscore_50` | 0.00312 | 0.0346 |
| 16 | `regime__hurst_50` | 0.00289 | 0.0568 |
| 17 | `regime__trend_strength_20` | 0.00281 | 0.0268 |
| 18 | `returns__cum_ret_50` | 0.00166 | 0.0406 |
| 19 | `regime__trend_strength_100` | 0.00134 | 0.1008 |
| 20 | `sequence_patterns__hh_count_10` | 0.00128 | 0.0530 |
| 21 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00104 | 0.0689 |
| 22 | `sequence_patterns__hh_count_5` | 0.00084 | 0.0320 |
| 23 | `microstructure__true_range_rel` | 0.00081 | 0.0449 |
| 24 | `microstructure__gap_filled` | 0.00067 | 0.0536 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility__atr_7` | 8.64 ⚠️ |
| `microstructure__true_range_rel` | 7.27 ⚠️ |
| `sequence_patterns__trend_structure_5` | 6.97 ⚠️ |
| `sequence_patterns__hh_count_5` | 6.43 ⚠️ |
| `regime__trend_strength_20` | 6.19 ⚠️ |
| `multi_timeframe__4h_atr_pct` | 5.48 ⚠️ |
| `momentum__stoch_d_9` | 5.47 ⚠️ |
| `returns__cum_ret_50` | 4.29 ✅ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 3.78 ✅ |
| `ichimoku__price_vs_tenkan` | 3.77 ✅ |
| `volume__vol_zscore_50` | 3.70 ✅ |
| `swing_position__dist_to_high_24` | 2.95 ✅ |
| `sequence_patterns__hh_count_10` | 2.84 ✅ |
| `regime__trend_strength_100` | 2.44 ✅ |
| `momentum__cci_21` | 2.25 ✅ |
| `returns__logret_lag_5` | 1.81 ✅ |
| `sequence_patterns__range_expansion_5_20` | 1.80 ✅ |
| `trend__dmp_28` | 1.78 ✅ |
| `volume__obv_change_10` | 1.45 ✅ |
| `ichimoku__cloud_thickness` | 1.36 ✅ |
| `microstructure__open_position` | 1.25 ✅ |
| `regime__hurst_50` | 1.24 ✅ |
| `time__dom_sin` | 1.15 ✅ |
| `microstructure__gap_filled` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.03399, top_mi=0.1085, max_vif=8.64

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

![joint_multi_timeframe_4h_atr_pct](plots/joint_multi_timeframe_4h_atr_pct.png)

![joint_returns_logret_lag_5](plots/joint_returns_logret_lag_5.png)
