# Feature Lab: mp_20260523_122830_QTUM_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `QTUM/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **220**
- After correlation prune: **184**
- After MI top-N: **60**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `regime__choppiness_14` | 0.01852 | 0.0407 |
| 2 | `macd_extended__bars_since_hist_flip` | 0.01681 | 0.0739 |
| 3 | `returns__logret_lag_8` | 0.01100 | 0.0725 |
| 4 | `volatility__bb_width_20` | 0.01056 | 0.0230 |
| 5 | `microstructure__open_position` | 0.01004 | 0.0368 |
| 6 | `swing_position__dist_to_high_24` | 0.00774 | 0.0528 |
| 7 | `regime__ret_skew_50` | 0.00708 | 0.0182 |
| 8 | `sequence_patterns__hh_count_5` | 0.00601 | 0.0406 |
| 9 | `sequence_patterns__ll_count_20` | 0.00564 | 0.0483 |
| 10 | `swing_position__dist_to_high_8` | 0.00417 | 0.0194 |
| 11 | `multi_timeframe__4h_ema_dist_20` | 0.00417 | 0.0179 |
| 12 | `returns__logret_lag_13` | 0.00372 | 0.0187 |
| 13 | `momentum__cci_28` | 0.00346 | 0.0899 |
| 14 | `momentum__stoch_d_9` | 0.00336 | 0.0310 |
| 15 | `returns__zscore_20` | 0.00330 | 0.0684 |
| 16 | `multi_timeframe__1d_ema_dist_20` | 0.00205 | 0.0473 |
| 17 | `microstructure__cvd_change_20` | 0.00179 | 0.0303 |
| 18 | `momentum__cci_21` | 0.00178 | 0.0544 |
| 19 | `trend__macd_signal` | 0.00149 | 0.0367 |
| 20 | `volume__obv_change_10` | 0.00134 | 0.0626 |
| 21 | `regime__is_strong_trend` | 0.00094 | 0.0652 |
| 22 | `trend__supertrend_dir` | 0.00088 | 0.0348 |
| 23 | `microstructure__gap_filled` | 0.00048 | 0.0185 |
| 24 | `time__is_europe` | 0.00025 | 0.0151 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__4h_ema_dist_20` | 8.91 ⚠️ |
| `momentum__cci_21` | 7.29 ⚠️ |
| `trend__macd_signal` | 6.91 ⚠️ |
| `momentum__cci_28` | 6.34 ⚠️ |
| `returns__zscore_20` | 5.33 ⚠️ |
| `momentum__stoch_d_9` | 4.43 ✅ |
| `swing_position__dist_to_high_24` | 3.69 ✅ |
| `volatility__bb_width_20` | 3.47 ✅ |
| `swing_position__dist_to_high_8` | 2.70 ✅ |
| `regime__choppiness_14` | 2.27 ✅ |
| `sequence_patterns__ll_count_20` | 2.20 ✅ |
| `multi_timeframe__1d_ema_dist_20` | 2.19 ✅ |
| `regime__ret_skew_50` | 2.18 ✅ |
| `trend__supertrend_dir` | 2.14 ✅ |
| `microstructure__cvd_change_20` | 1.92 ✅ |
| `sequence_patterns__hh_count_5` | 1.72 ✅ |
| `volume__obv_change_10` | 1.62 ✅ |
| `regime__is_strong_trend` | 1.28 ✅ |
| `returns__logret_lag_13` | 1.27 ✅ |
| `microstructure__open_position` | 1.19 ✅ |
| `returns__logret_lag_8` | 1.19 ✅ |
| `macd_extended__bars_since_hist_flip` | 1.16 ✅ |
| `time__is_europe` | 1.10 ✅ |
| `microstructure__gap_filled` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.01852, top_mi=0.0899, max_vif=8.91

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

![joint_macd_extended_bars_since_hist_flip](plots/joint_macd_extended_bars_since_hist_flip.png)

![joint_regime_choppiness_14](plots/joint_regime_choppiness_14.png)

![joint_returns_logret_lag_8](plots/joint_returns_logret_lag_8.png)
