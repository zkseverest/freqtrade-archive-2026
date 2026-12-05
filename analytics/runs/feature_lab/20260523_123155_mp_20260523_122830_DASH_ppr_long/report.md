# Feature Lab: mp_20260523_122830_DASH_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `DASH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **221**
- After correlation prune: **177**
- After MI top-N: **60**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volatility__realized_vol_10` | 0.01966 | 0.1046 |
| 2 | `volatility__atr_ratio_200` | 0.01220 | 0.0470 |
| 3 | `microstructure__cvd_change_50` | 0.01075 | 0.0327 |
| 4 | `trend__macd_hist` | 0.01012 | 0.0152 |
| 5 | `volume__eom_14` | 0.00985 | 0.0762 |
| 6 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00819 | 0.0590 |
| 7 | `sequence_patterns__close_pos_in_3_range` | 0.00788 | 0.0203 |
| 8 | `multi_timeframe__1d_trend` | 0.00643 | 0.0709 |
| 9 | `momentum__rsi_50` | 0.00570 | 0.0680 |
| 10 | `returns__logret_lag_1` | 0.00556 | 0.0240 |
| 11 | `trend__adx_28` | 0.00547 | 0.0330 |
| 12 | `sequence_patterns__dir_signature_4` | 0.00523 | 0.1374 |
| 13 | `momentum__stoch_d_9` | 0.00391 | 0.0615 |
| 14 | `time__is_overlap_eu_us` | 0.00355 | 0.0154 |
| 15 | `regime__choppiness_28` | 0.00352 | 0.0237 |
| 16 | `sequence_patterns__inside_bar_density_10` | 0.00283 | 0.0905 |
| 17 | `sequence_patterns__same_dir_count_8` | 0.00274 | 0.0495 |
| 18 | `sequence_patterns__outside_bar_density_20` | 0.00234 | 0.0308 |
| 19 | `multi_timeframe__4h_ema_cross` | 0.00168 | 0.0491 |
| 20 | `multi_timeframe__1d_atr_pct` | 0.00159 | 0.0667 |
| 21 | `sequence_patterns__hl_count_20` | 0.00155 | 0.0525 |
| 22 | `ichimoku__chikou_above_price` | 0.00127 | 0.0532 |
| 23 | `time__is_weekend` | 0.00127 | 0.0336 |
| 24 | `microstructure__gap_open` | 0.00103 | 0.0259 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility__atr_ratio_200` | 9.58 ⚠️ |
| `volatility__realized_vol_10` | 7.94 ⚠️ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 6.50 ⚠️ |
| `multi_timeframe__1d_atr_pct` | 5.27 ⚠️ |
| `momentum__rsi_50` | 3.86 ✅ |
| `multi_timeframe__1d_trend` | 3.48 ✅ |
| `volume__eom_14` | 3.14 ✅ |
| `trend__macd_hist` | 2.44 ✅ |
| `momentum__stoch_d_9` | 2.44 ✅ |
| `multi_timeframe__4h_ema_cross` | 2.13 ✅ |
| `ichimoku__chikou_above_price` | 2.03 ✅ |
| `sequence_patterns__hl_count_20` | 1.95 ✅ |
| `microstructure__cvd_change_50` | 1.94 ✅ |
| `sequence_patterns__same_dir_count_8` | 1.87 ✅ |
| `returns__logret_lag_1` | 1.44 ✅ |
| `sequence_patterns__dir_signature_4` | 1.38 ✅ |
| `trend__adx_28` | 1.37 ✅ |
| `regime__choppiness_28` | 1.28 ✅ |
| `sequence_patterns__outside_bar_density_20` | 1.28 ✅ |
| `time__is_weekend` | 1.26 ✅ |
| `sequence_patterns__close_pos_in_3_range` | 1.17 ✅ |
| `sequence_patterns__inside_bar_density_10` | 1.17 ✅ |
| `time__is_overlap_eu_us` | 1.09 ✅ |
| `microstructure__gap_open` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.01966, top_mi=0.1374, max_vif=9.58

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

![joint_microstructure_cvd_change_50](plots/joint_microstructure_cvd_change_50.png)

![joint_volatility_atr_ratio_200](plots/joint_volatility_atr_ratio_200.png)

![joint_volatility_realized_vol_10](plots/joint_volatility_realized_vol_10.png)
