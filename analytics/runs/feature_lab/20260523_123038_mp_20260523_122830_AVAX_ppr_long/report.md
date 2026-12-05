# Feature Lab: mp_20260523_122830_AVAX_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `AVAX/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **172**
- After MI top-N: **60**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `macd_extended__bars_since_macd_zero_cross` | 0.01331 | 0.0391 |
| 2 | `volatility__realized_vol_60` | 0.01227 | 0.1194 |
| 3 | `returns__logret_lag_1` | 0.01145 | 0.0630 |
| 4 | `returns__autocorr_1_50` | 0.01104 | 0.0280 |
| 5 | `returns__autocorr_1_20` | 0.00822 | 0.0302 |
| 6 | `time__hour_sin` | 0.00614 | 0.0536 |
| 7 | `volatility__gk_vol_10` | 0.00530 | 0.0248 |
| 8 | `sequence_patterns__range_expansion_10_50` | 0.00406 | 0.0605 |
| 9 | `momentum__cci_14` | 0.00343 | 0.1010 |
| 10 | `momentum__willr_28` | 0.00311 | 0.0657 |
| 11 | `trend__macd_hist` | 0.00272 | 0.0354 |
| 12 | `returns__logret_lag_13` | 0.00252 | 0.0321 |
| 13 | `swing_position__dist_to_high_120` | 0.00212 | 0.0509 |
| 14 | `swing_position__dist_to_low_240` | 0.00209 | 0.0493 |
| 15 | `trend__ema_spread_50_200` | 0.00185 | 0.0521 |
| 16 | `sequence_patterns__hl_count_5` | 0.00181 | 0.0844 |
| 17 | `swing_position__dist_to_low_120` | 0.00175 | 0.0333 |
| 18 | `microstructure__gap_filled` | 0.00161 | 0.0532 |
| 19 | `volatility__realized_vol_10` | 0.00157 | 0.0576 |
| 20 | `multi_timeframe__4h_rsi_14` | 0.00136 | 0.0398 |
| 21 | `volatility__atr_ratio_200` | 0.00127 | 0.0358 |
| 22 | `macd_extended__hist_persistence` | 0.00106 | 0.0523 |
| 23 | `sequence_patterns__same_dir_count_3` | 0.00081 | 0.0257 |
| 24 | `time__is_us` | 0.00004 | 0.0627 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__4h_rsi_14` | 8.05 ⚠️ |
| `volatility__gk_vol_10` | 7.76 ⚠️ |
| `volatility__realized_vol_60` | 6.71 ⚠️ |
| `volatility__realized_vol_10` | 6.66 ⚠️ |
| `sequence_patterns__range_expansion_10_50` | 6.32 ⚠️ |
| `trend__ema_spread_50_200` | 5.75 ⚠️ |
| `volatility__atr_ratio_200` | 5.01 ⚠️ |
| `time__hour_sin` | 3.38 ✅ |
| `time__is_us` | 3.34 ✅ |
| `swing_position__dist_to_high_120` | 3.17 ✅ |
| `momentum__willr_28` | 2.72 ✅ |
| `swing_position__dist_to_low_120` | 2.65 ✅ |
| `returns__logret_lag_1` | 2.06 ✅ |
| `momentum__cci_14` | 2.00 ✅ |
| `returns__autocorr_1_20` | 1.86 ✅ |
| `trend__macd_hist` | 1.78 ✅ |
| `swing_position__dist_to_low_240` | 1.72 ✅ |
| `returns__autocorr_1_50` | 1.70 ✅ |
| `sequence_patterns__hl_count_5` | 1.51 ✅ |
| `macd_extended__bars_since_macd_zero_cross` | 1.24 ✅ |
| `macd_extended__hist_persistence` | 1.20 ✅ |
| `sequence_patterns__same_dir_count_3` | 1.19 ✅ |
| `returns__logret_lag_13` | 1.15 ✅ |
| `microstructure__gap_filled` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.01331, top_mi=0.1194, max_vif=8.05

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

![joint_returns_logret_lag_1](plots/joint_returns_logret_lag_1.png)

![joint_volatility_realized_vol_60](plots/joint_volatility_realized_vol_60.png)
