# Feature Lab: mp_20260523_122830_AVAX_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `AVAX/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **225**
- After correlation prune: **189**
- After MI top-N: **60**
- After permutation importance: **22**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume__obv` | 0.02280 | 0.0501 |
| 2 | `multi_timeframe__1d_atr_pct` | 0.01418 | 0.2142 |
| 3 | `trend__adx_28` | 0.00729 | 0.0109 |
| 4 | `time__dow_sin` | 0.00508 | 0.0145 |
| 5 | `swing_position__dist_to_low_240` | 0.00477 | 0.0100 |
| 6 | `regime__choppiness_28` | 0.00471 | 0.0110 |
| 7 | `volatility__atr_ratio_200` | 0.00443 | 0.0133 |
| 8 | `ichimoku__price_to_cloud_top` | 0.00383 | 0.0112 |
| 9 | `returns__autocorr_1_50` | 0.00379 | 0.0138 |
| 10 | `time__dom_sin` | 0.00297 | 0.0199 |
| 11 | `momentum__cci_28` | 0.00229 | 0.0137 |
| 12 | `time__hours_to_friday_8utc` | 0.00201 | 0.0144 |
| 13 | `ichimoku__chikou_dist` | 0.00173 | 0.0096 |
| 14 | `macd_extended__signal_zscore_50` | 0.00132 | 0.0129 |
| 15 | `volatility__realized_vol_10` | 0.00120 | 0.0164 |
| 16 | `volatility__realized_vol_60` | 0.00103 | 0.0649 |
| 17 | `trend__macd` | 0.00085 | 0.0106 |
| 18 | `multi_timeframe__1d_ema_dist_20` | 0.00067 | 0.2111 |
| 19 | `momentum__rsi_50` | 0.00050 | 0.0121 |
| 20 | `returns__logret_lag_2` | 0.00046 | 0.0116 |
| 21 | `microstructure__cvd_change_50` | 0.00017 | 0.0150 |
| 22 | `sequence_patterns__is_inside_bar` | 0.00012 | 0.0110 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `momentum__rsi_50` | 9.42 ⚠️ |
| `multi_timeframe__1d_ema_dist_20` | 8.06 ⚠️ |
| `multi_timeframe__1d_atr_pct` | 7.41 ⚠️ |
| `ichimoku__price_to_cloud_top` | 6.87 ⚠️ |
| `trend__macd` | 4.69 ✅ |
| `volatility__atr_ratio_200` | 4.47 ✅ |
| `ichimoku__chikou_dist` | 4.40 ✅ |
| `macd_extended__signal_zscore_50` | 4.10 ✅ |
| `volatility__realized_vol_10` | 3.07 ✅ |
| `momentum__cci_28` | 2.77 ✅ |
| `volatility__realized_vol_60` | 2.74 ✅ |
| `regime__choppiness_28` | 2.39 ✅ |
| `microstructure__cvd_change_50` | 2.27 ✅ |
| `time__dow_sin` | 2.08 ✅ |
| `time__hours_to_friday_8utc` | 1.95 ✅ |
| `swing_position__dist_to_low_240` | 1.80 ✅ |
| `volume__obv` | 1.58 ✅ |
| `trend__adx_28` | 1.33 ✅ |
| `returns__autocorr_1_50` | 1.20 ✅ |
| `returns__logret_lag_2` | 1.10 ✅ |
| `time__dom_sin` | 1.10 ✅ |
| `sequence_patterns__is_inside_bar` | 1.00 ✅ |

## Decision

**MODEL_LAB** — final=22, top_perm=0.02280, top_mi=0.2142, max_vif=9.42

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

![joint_multi_timeframe_1d_atr_pct](plots/joint_multi_timeframe_1d_atr_pct.png)

![joint_trend_adx_28](plots/joint_trend_adx_28.png)

![joint_volume_obv](plots/joint_volume_obv.png)
