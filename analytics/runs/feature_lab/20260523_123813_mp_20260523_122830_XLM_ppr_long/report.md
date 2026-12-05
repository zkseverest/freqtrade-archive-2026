# Feature Lab: mp_20260523_122830_XLM_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `XLM/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **218**
- After correlation prune: **173**
- After MI top-N: **60**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `macd_extended__price_macd_corr_20` | 0.02279 | 0.0535 |
| 2 | `ichimoku__tk_spread` | 0.01775 | 0.0481 |
| 3 | `momentum__stoch_d_14` | 0.01526 | 0.0684 |
| 4 | `regime__vol_regime` | 0.01139 | 0.0433 |
| 5 | `returns__logret_lag_2` | 0.01091 | 0.1128 |
| 6 | `regime__choppiness_14` | 0.00972 | 0.0773 |
| 7 | `multi_timeframe__4h_adx` | 0.00915 | 0.0571 |
| 8 | `returns__ret_lag_3` | 0.00808 | 0.0267 |
| 9 | `returns__autocorr_1_50` | 0.00747 | 0.0271 |
| 10 | `microstructure__cvd_rel_20` | 0.00705 | 0.0273 |
| 11 | `swing_position__dist_to_high_12` | 0.00452 | 0.0341 |
| 12 | `sequence_patterns__outside_bar_density_20` | 0.00442 | 0.0299 |
| 13 | `time__is_sunday` | 0.00351 | 0.0852 |
| 14 | `time__hours_to_friday_8utc` | 0.00184 | 0.0354 |
| 15 | `microstructure__cvd_change_50` | 0.00146 | 0.0324 |
| 16 | `multi_timeframe__1d_atr_pct` | 0.00076 | 0.0810 |
| 17 | `volatility__realized_vol_30` | 0.00073 | 0.0704 |
| 18 | `multi_timeframe__1d_trend` | 0.00027 | 0.0415 |
| 19 | `returns__ret_lag_13` | 0.00022 | 0.0677 |
| 20 | `returns__zscore_100` | 0.00018 | 0.0358 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `swing_position__dist_to_high_12` | 5.91 ⚠️ |
| `momentum__stoch_d_14` | 5.43 ⚠️ |
| `microstructure__cvd_rel_20` | 2.74 ✅ |
| `ichimoku__tk_spread` | 2.71 ✅ |
| `volatility__realized_vol_30` | 2.67 ✅ |
| `regime__choppiness_14` | 2.56 ✅ |
| `returns__zscore_100` | 2.38 ✅ |
| `multi_timeframe__1d_atr_pct` | 1.89 ✅ |
| `microstructure__cvd_change_50` | 1.82 ✅ |
| `multi_timeframe__4h_adx` | 1.66 ✅ |
| `regime__vol_regime` | 1.42 ✅ |
| `macd_extended__price_macd_corr_20` | 1.36 ✅ |
| `returns__ret_lag_13` | 1.36 ✅ |
| `multi_timeframe__1d_trend` | 1.35 ✅ |
| `returns__logret_lag_2` | 1.32 ✅ |
| `returns__ret_lag_3` | 1.30 ✅ |
| `time__is_sunday` | 1.27 ✅ |
| `returns__autocorr_1_50` | 1.26 ✅ |
| `time__hours_to_friday_8utc` | 1.23 ✅ |
| `sequence_patterns__outside_bar_density_20` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.02279, top_mi=0.1128, max_vif=5.91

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

![joint_ichimoku_tk_spread](plots/joint_ichimoku_tk_spread.png)

![joint_macd_extended_price_macd_corr_20](plots/joint_macd_extended_price_macd_corr_20.png)

![joint_momentum_stoch_d_14](plots/joint_momentum_stoch_d_14.png)
