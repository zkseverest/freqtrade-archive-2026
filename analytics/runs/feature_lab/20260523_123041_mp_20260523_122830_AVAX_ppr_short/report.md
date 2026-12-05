# Feature Lab: mp_20260523_122830_AVAX_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `AVAX/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **173**
- After MI top-N: **60**
- After permutation importance: **21**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `macd_extended__hist_energy_20` | 0.01946 | 0.0430 |
| 2 | `regime__trend_strength_100` | 0.01905 | 0.0706 |
| 3 | `volatility__realized_vol_60` | 0.01640 | 0.0367 |
| 4 | `sequence_patterns__is_nr4` | 0.01028 | 0.0621 |
| 5 | `sequence_patterns__ll_count_10` | 0.00652 | 0.0360 |
| 6 | `multi_timeframe__1d_trend` | 0.00611 | 0.0203 |
| 7 | `trend__adx_28` | 0.00598 | 0.0270 |
| 8 | `multi_timeframe__4h_adx` | 0.00564 | 0.0464 |
| 9 | `volume__obv_change_50` | 0.00529 | 0.0797 |
| 10 | `volume__obv` | 0.00481 | 0.0426 |
| 11 | `volume__vol_ratio_20` | 0.00315 | 0.0543 |
| 12 | `momentum__cci_14` | 0.00257 | 0.0201 |
| 13 | `multi_timeframe__1d_atr_pct` | 0.00233 | 0.0172 |
| 14 | `macd_extended__hist_persistence` | 0.00194 | 0.0501 |
| 15 | `swing_position__dist_to_low_12` | 0.00162 | 0.0420 |
| 16 | `ichimoku__price_vs_cloud` | 0.00149 | 0.0697 |
| 17 | `microstructure__cvd_change_20` | 0.00092 | 0.0258 |
| 18 | `time__is_europe` | 0.00088 | 0.0172 |
| 19 | `sequence_patterns__outside_bar_density_10` | 0.00053 | 0.0222 |
| 20 | `ichimoku__price_to_cloud_bot` | 0.00051 | 0.0221 |
| 21 | `sequence_patterns__outside_bar_density_20` | 0.00001 | 0.0527 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ichimoku__price_to_cloud_bot` | 5.21 ⚠️ |
| `multi_timeframe__1d_atr_pct` | 4.56 ✅ |
| `ichimoku__price_vs_cloud` | 3.59 ✅ |
| `multi_timeframe__1d_trend` | 3.43 ✅ |
| `volatility__realized_vol_60` | 3.35 ✅ |
| `swing_position__dist_to_low_12` | 2.78 ✅ |
| `regime__trend_strength_100` | 2.73 ✅ |
| `sequence_patterns__ll_count_10` | 2.63 ✅ |
| `macd_extended__hist_energy_20` | 2.53 ✅ |
| `sequence_patterns__outside_bar_density_10` | 2.43 ✅ |
| `volume__obv_change_50` | 2.26 ✅ |
| `sequence_patterns__outside_bar_density_20` | 2.23 ✅ |
| `microstructure__cvd_change_20` | 2.22 ✅ |
| `multi_timeframe__4h_adx` | 1.62 ✅ |
| `momentum__cci_14` | 1.53 ✅ |
| `trend__adx_28` | 1.52 ✅ |
| `volume__obv` | 1.52 ✅ |
| `volume__vol_ratio_20` | 1.19 ✅ |
| `macd_extended__hist_persistence` | 1.16 ✅ |
| `sequence_patterns__is_nr4` | 1.11 ✅ |
| `time__is_europe` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=21, top_perm=0.01946, top_mi=0.0797, max_vif=5.21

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

![joint_macd_extended_hist_energy_20](plots/joint_macd_extended_hist_energy_20.png)

![joint_regime_trend_strength_100](plots/joint_regime_trend_strength_100.png)

![joint_volatility_realized_vol_60](plots/joint_volatility_realized_vol_60.png)
