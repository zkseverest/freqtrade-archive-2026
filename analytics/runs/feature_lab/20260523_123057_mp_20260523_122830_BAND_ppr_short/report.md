# Feature Lab: mp_20260523_122830_BAND_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `BAND/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **221**
- After correlation prune: **180**
- After MI top-N: **60**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `returns__logret_lag_3` | 0.06118 | 0.0299 |
| 2 | `multi_timeframe__1d_trend` | 0.01886 | 0.0472 |
| 3 | `macd_extended__bars_since_hist_flip` | 0.01875 | 0.0993 |
| 4 | `macd_extended__price_macd_corr_10` | 0.00993 | 0.0320 |
| 5 | `multi_timeframe__4h_adx` | 0.00662 | 0.0394 |
| 6 | `regime__hurst_50` | 0.00643 | 0.0240 |
| 7 | `microstructure__close_position` | 0.00641 | 0.0369 |
| 8 | `momentum__willr_14` | 0.00622 | 0.0391 |
| 9 | `volume__vol_ratio_20` | 0.00569 | 0.0405 |
| 10 | `time__is_us` | 0.00545 | 0.0187 |
| 11 | `volatility__atr_ratio_200` | 0.00530 | 0.0159 |
| 12 | `swing_position__dist_to_low_8` | 0.00296 | 0.0372 |
| 13 | `sequence_patterns__close_pos_in_5_range` | 0.00270 | 0.0503 |
| 14 | `volume__obv_change_50` | 0.00270 | 0.0217 |
| 15 | `time__is_asia` | 0.00221 | 0.0198 |
| 16 | `time__dom_sin` | 0.00184 | 0.0224 |
| 17 | `swing_position__dist_to_high_16` | 0.00166 | 0.0197 |
| 18 | `sequence_patterns__lh_count_20` | 0.00137 | 0.0149 |
| 19 | `macd_extended__macd_zscore_50` | 0.00095 | 0.0174 |
| 20 | `volume__vol_ratio_100` | 0.00092 | 0.0532 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `momentum__willr_14` | 5.56 ⚠️ |
| `volume__vol_ratio_100` | 4.76 ✅ |
| `swing_position__dist_to_high_16` | 4.35 ✅ |
| `volume__vol_ratio_20` | 4.27 ✅ |
| `swing_position__dist_to_low_8` | 3.63 ✅ |
| `macd_extended__macd_zscore_50` | 2.79 ✅ |
| `sequence_patterns__lh_count_20` | 2.41 ✅ |
| `sequence_patterns__close_pos_in_5_range` | 2.26 ✅ |
| `volatility__atr_ratio_200` | 1.95 ✅ |
| `time__is_us` | 1.64 ✅ |
| `time__is_asia` | 1.56 ✅ |
| `multi_timeframe__1d_trend` | 1.34 ✅ |
| `multi_timeframe__4h_adx` | 1.31 ✅ |
| `regime__hurst_50` | 1.27 ✅ |
| `microstructure__close_position` | 1.26 ✅ |
| `returns__logret_lag_3` | 1.21 ✅ |
| `macd_extended__price_macd_corr_10` | 1.16 ✅ |
| `macd_extended__bars_since_hist_flip` | 1.15 ✅ |
| `time__dom_sin` | 1.11 ✅ |
| `volume__obv_change_50` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.06118, top_mi=0.0993, max_vif=5.56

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

![joint_multi_timeframe_1d_trend](plots/joint_multi_timeframe_1d_trend.png)

![joint_returns_logret_lag_3](plots/joint_returns_logret_lag_3.png)
