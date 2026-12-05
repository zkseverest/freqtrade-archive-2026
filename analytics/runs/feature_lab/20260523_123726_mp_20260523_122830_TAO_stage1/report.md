# Feature Lab: mp_20260523_122830_TAO_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `TAO/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **225**
- After correlation prune: **186**
- After MI top-N: **60**
- After permutation importance: **23**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume__obv` | 0.01336 | 0.0513 |
| 2 | `macd_extended__signal_zscore_50` | 0.01319 | 0.0117 |
| 3 | `volume__mfi_14` | 0.01113 | 0.0089 |
| 4 | `regime__choppiness_28` | 0.00702 | 0.0120 |
| 5 | `volatility__realized_vol_10` | 0.00620 | 0.0202 |
| 6 | `returns__autocorr_1_50` | 0.00610 | 0.0097 |
| 7 | `multi_timeframe__1d_atr_pct` | 0.00486 | 0.2177 |
| 8 | `microstructure__cvd_change_50` | 0.00428 | 0.0090 |
| 9 | `macd_extended__hist_energy_20` | 0.00391 | 0.0141 |
| 10 | `swing_position__swing_pos_240` | 0.00367 | 0.0217 |
| 11 | `sequence_patterns__inside_bar_density_20` | 0.00355 | 0.0198 |
| 12 | `volume__obv_change_10` | 0.00292 | 0.0101 |
| 13 | `regime__trend_strength_50` | 0.00192 | 0.0251 |
| 14 | `sequence_patterns__trend_structure_10` | 0.00175 | 0.0165 |
| 15 | `regime__trend_strength_100` | 0.00150 | 0.0236 |
| 16 | `macd_extended__price_macd_corr_10` | 0.00149 | 0.0090 |
| 17 | `volatility__atr_ratio_200` | 0.00132 | 0.0086 |
| 18 | `momentum__cci_14` | 0.00112 | 0.0099 |
| 19 | `sequence_patterns__range_expansion_5_20` | 0.00080 | 0.0118 |
| 20 | `multi_timeframe__4h_ema_dist_20` | 0.00071 | 0.4236 |
| 21 | `volatility__bb_width_20` | 0.00069 | 0.0105 |
| 22 | `multi_timeframe__4h_price_vs_ema200` | 0.00016 | 0.4280 |
| 23 | `sequence_patterns__is_wr7` | 0.00008 | 0.0095 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__4h_ema_dist_20` | 9.37 ⚠️ |
| `regime__trend_strength_50` | 9.04 ⚠️ |
| `volatility__bb_width_20` | 4.63 ✅ |
| `regime__trend_strength_100` | 4.29 ✅ |
| `macd_extended__signal_zscore_50` | 4.23 ✅ |
| `volatility__atr_ratio_200` | 4.08 ✅ |
| `multi_timeframe__4h_price_vs_ema200` | 3.84 ✅ |
| `volatility__realized_vol_10` | 3.83 ✅ |
| `swing_position__swing_pos_240` | 3.82 ✅ |
| `multi_timeframe__1d_atr_pct` | 3.69 ✅ |
| `macd_extended__hist_energy_20` | 2.97 ✅ |
| `volume__mfi_14` | 2.80 ✅ |
| `microstructure__cvd_change_50` | 2.34 ✅ |
| `sequence_patterns__trend_structure_10` | 2.08 ✅ |
| `regime__choppiness_28` | 2.03 ✅ |
| `momentum__cci_14` | 1.99 ✅ |
| `sequence_patterns__range_expansion_5_20` | 1.31 ✅ |
| `returns__autocorr_1_50` | 1.24 ✅ |
| `macd_extended__price_macd_corr_10` | 1.22 ✅ |
| `volume__obv` | 1.19 ✅ |
| `sequence_patterns__inside_bar_density_20` | 1.05 ✅ |
| `sequence_patterns__is_wr7` | 1.02 ✅ |
| `volume__obv_change_10` | 1.00 ✅ |

## Decision

**MODEL_LAB** — final=23, top_perm=0.01336, top_mi=0.4280, max_vif=9.37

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

![joint_macd_extended_signal_zscore_50](plots/joint_macd_extended_signal_zscore_50.png)

![joint_volume_mfi_14](plots/joint_volume_mfi_14.png)

![joint_volume_obv](plots/joint_volume_obv.png)
