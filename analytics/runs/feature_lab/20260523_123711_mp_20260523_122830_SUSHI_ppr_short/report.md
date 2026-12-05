# Feature Lab: mp_20260523_122830_SUSHI_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `SUSHI/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **220**
- After correlation prune: **180**
- After MI top-N: **60**
- After permutation importance: **23**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `regime__hurst_50` | 0.02948 | 0.0310 |
| 2 | `returns__autocorr_1_50` | 0.01868 | 0.0269 |
| 3 | `ichimoku__cloud_thickness` | 0.01424 | 0.0477 |
| 4 | `regime__ret_skew_50` | 0.01423 | 0.0328 |
| 5 | `trend__ema_dist_10` | 0.01035 | 0.0324 |
| 6 | `regime__choppiness_28` | 0.00788 | 0.0324 |
| 7 | `ichimoku__chikou_vs_cloud_bot_26` | 0.00662 | 0.0366 |
| 8 | `volatility__realized_vol_60` | 0.00563 | 0.0610 |
| 9 | `macd_extended__bars_since_macd_zero_cross` | 0.00425 | 0.0398 |
| 10 | `multi_timeframe__4h_price_vs_ema200` | 0.00371 | 0.0619 |
| 11 | `regime__vol_regime` | 0.00360 | 0.0221 |
| 12 | `returns__autocorr_1_20` | 0.00293 | 0.0265 |
| 13 | `microstructure__gap_filled` | 0.00252 | 0.0229 |
| 14 | `sequence_patterns__range_expansion_10_50` | 0.00230 | 0.1056 |
| 15 | `volatility__gk_vol_30` | 0.00213 | 0.0246 |
| 16 | `volume__mfi_14` | 0.00169 | 0.0213 |
| 17 | `time__is_weekend` | 0.00101 | 0.0226 |
| 18 | `time__hours_to_friday_8utc` | 0.00100 | 0.0733 |
| 19 | `regime__is_strong_trend` | 0.00088 | 0.0643 |
| 20 | `sequence_patterns__same_dir_count_5` | 0.00068 | 0.0244 |
| 21 | `sequence_patterns__same_dir_count_3` | 0.00063 | 0.0317 |
| 22 | `macd_extended__divergence_5` | 0.00049 | 0.0653 |
| 23 | `momentum__rsi_28` | 0.00028 | 0.0408 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `momentum__rsi_28` | 6.99 ⚠️ |
| `ichimoku__chikou_vs_cloud_bot_26` | 3.83 ✅ |
| `sequence_patterns__range_expansion_10_50` | 2.87 ✅ |
| `regime__vol_regime` | 2.75 ✅ |
| `volume__mfi_14` | 2.67 ✅ |
| `trend__ema_dist_10` | 2.62 ✅ |
| `returns__autocorr_1_50` | 2.39 ✅ |
| `volatility__gk_vol_30` | 2.31 ✅ |
| `volatility__realized_vol_60` | 2.24 ✅ |
| `sequence_patterns__same_dir_count_5` | 2.01 ✅ |
| `returns__autocorr_1_20` | 1.84 ✅ |
| `regime__hurst_50` | 1.75 ✅ |
| `regime__ret_skew_50` | 1.66 ✅ |
| `regime__is_strong_trend` | 1.61 ✅ |
| `regime__choppiness_28` | 1.60 ✅ |
| `time__is_weekend` | 1.59 ✅ |
| `macd_extended__bars_since_macd_zero_cross` | 1.57 ✅ |
| `time__hours_to_friday_8utc` | 1.52 ✅ |
| `sequence_patterns__same_dir_count_3` | 1.52 ✅ |
| `multi_timeframe__4h_price_vs_ema200` | 1.42 ✅ |
| `ichimoku__cloud_thickness` | 1.22 ✅ |
| `macd_extended__divergence_5` | 1.15 ✅ |
| `microstructure__gap_filled` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=23, top_perm=0.02948, top_mi=0.1056, max_vif=6.99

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

![joint_ichimoku_cloud_thickness](plots/joint_ichimoku_cloud_thickness.png)

![joint_regime_hurst_50](plots/joint_regime_hurst_50.png)

![joint_returns_autocorr_1_50](plots/joint_returns_autocorr_1_50.png)
