# Feature Lab: mp_20260523_122830_ZEC_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ZEC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **220**
- After correlation prune: **178**
- After MI top-N: **60**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `macd_extended__bars_since_macd_zero_cross` | 0.02028 | 0.0675 |
| 2 | `volume__cmf_50` | 0.01384 | 0.0241 |
| 3 | `returns__logret_lag_2` | 0.01310 | 0.0161 |
| 4 | `sequence_patterns__same_dir_count_5` | 0.01106 | 0.0358 |
| 5 | `swing_position__swing_pos_240` | 0.01042 | 0.0252 |
| 6 | `volatility__atr_ratio_100` | 0.00911 | 0.0591 |
| 7 | `regime__trend_strength_100` | 0.00476 | 0.0252 |
| 8 | `microstructure__cvd_rel_20` | 0.00434 | 0.0291 |
| 9 | `volume__vol_ratio_50` | 0.00321 | 0.0287 |
| 10 | `volatility__atr_7` | 0.00297 | 0.0173 |
| 11 | `returns__zscore_50` | 0.00199 | 0.0294 |
| 12 | `momentum__cci_28` | 0.00193 | 0.0642 |
| 13 | `returns__autocorr_1_20` | 0.00172 | 0.0469 |
| 14 | `multi_timeframe__1d_atr_pct` | 0.00160 | 0.0410 |
| 15 | `time__hour_sin` | 0.00137 | 0.0395 |
| 16 | `sequence_patterns__hl_count_20` | 0.00107 | 0.0256 |
| 17 | `time__is_sunday` | 0.00097 | 0.0764 |
| 18 | `volume__obv` | 0.00090 | 0.0226 |
| 19 | `sequence_patterns__ll_count_10` | 0.00083 | 0.0598 |
| 20 | `ichimoku__chikou_above_price` | 0.00068 | 0.0537 |
| 21 | `time__is_monday` | 0.00058 | 0.0577 |
| 22 | `regime__choppiness_14` | 0.00050 | 0.1029 |
| 23 | `time__is_friday` | 0.00046 | 0.0257 |
| 24 | `ichimoku__senkou_a_vs_b` | 0.00028 | 0.0517 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility__atr_7` | 7.68 ⚠️ |
| `multi_timeframe__1d_atr_pct` | 7.21 ⚠️ |
| `volume__obv` | 5.43 ⚠️ |
| `returns__zscore_50` | 4.86 ✅ |
| `volatility__atr_ratio_100` | 4.61 ✅ |
| `sequence_patterns__hl_count_20` | 3.46 ✅ |
| `swing_position__swing_pos_240` | 2.98 ✅ |
| `ichimoku__chikou_above_price` | 2.91 ✅ |
| `regime__trend_strength_100` | 2.71 ✅ |
| `momentum__cci_28` | 2.46 ✅ |
| `microstructure__cvd_rel_20` | 2.41 ✅ |
| `sequence_patterns__ll_count_10` | 2.28 ✅ |
| `returns__logret_lag_2` | 2.13 ✅ |
| `ichimoku__senkou_a_vs_b` | 1.98 ✅ |
| `volume__cmf_50` | 1.56 ✅ |
| `volume__vol_ratio_50` | 1.47 ✅ |
| `regime__choppiness_14` | 1.42 ✅ |
| `sequence_patterns__same_dir_count_5` | 1.31 ✅ |
| `time__is_monday` | 1.24 ✅ |
| `time__is_sunday` | 1.23 ✅ |
| `time__is_friday` | 1.19 ✅ |
| `returns__autocorr_1_20` | 1.18 ✅ |
| `macd_extended__bars_since_macd_zero_cross` | 1.13 ✅ |
| `time__hour_sin` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.02028, top_mi=0.1029, max_vif=7.68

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

![joint_macd_extended_bars_since_macd_zero_cross](plots/joint_macd_extended_bars_since_macd_zero_cross.png)

![joint_returns_logret_lag_2](plots/joint_returns_logret_lag_2.png)

![joint_volume_cmf_50](plots/joint_volume_cmf_50.png)
