# Feature Lab: mp_20260523_122830_OP_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `OP/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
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
| 1 | `volume__vol_ratio_100` | 0.03794 | 0.0643 |
| 2 | `returns__ret_lag_2` | 0.01420 | 0.0854 |
| 3 | `volume__obv_change_10` | 0.01183 | 0.1249 |
| 4 | `macd_extended__price_macd_corr_20` | 0.01018 | 0.0289 |
| 5 | `multi_timeframe__4h_atr_pct` | 0.00766 | 0.1228 |
| 6 | `multi_timeframe__1d_trend` | 0.00477 | 0.0281 |
| 7 | `momentum__stoch_d_14` | 0.00462 | 0.0883 |
| 8 | `macd_extended__hist_acceleration` | 0.00390 | 0.0250 |
| 9 | `trend__dmp_28` | 0.00344 | 0.0448 |
| 10 | `trend__ema_spread_50_200` | 0.00308 | 0.0351 |
| 11 | `volatility__atr_ratio_200` | 0.00292 | 0.0834 |
| 12 | `sequence_patterns__inside_bar_density_20` | 0.00282 | 0.0262 |
| 13 | `macd_extended__hist_energy_20` | 0.00201 | 0.0557 |
| 14 | `swing_position__dist_to_high_24` | 0.00197 | 0.0470 |
| 15 | `momentum__cci_14` | 0.00159 | 0.0538 |
| 16 | `momentum__roc_10` | 0.00136 | 0.0301 |
| 17 | `time__is_asia` | 0.00100 | 0.0733 |
| 18 | `macd_extended__signal_zscore_50` | 0.00073 | 0.0233 |
| 19 | `sequence_patterns__ll_count_5` | 0.00060 | 0.0597 |
| 20 | `sequence_patterns__same_dir_count_5` | 0.00055 | 0.0376 |
| 21 | `macd_extended__bars_since_hist_flip` | 0.00039 | 0.0267 |
| 22 | `sequence_patterns__trend_structure_5` | 0.00038 | 0.0254 |
| 23 | `trend__dmn_28` | 0.00033 | 0.0293 |
| 24 | `swing_position__dist_to_high_48` | 0.00000 | 0.0413 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `sequence_patterns__trend_structure_5` | 8.92 ⚠️ |
| `sequence_patterns__ll_count_5` | 7.13 ⚠️ |
| `momentum__stoch_d_14` | 5.16 ⚠️ |
| `momentum__roc_10` | 4.65 ✅ |
| `trend__ema_spread_50_200` | 4.40 ✅ |
| `swing_position__dist_to_high_24` | 4.32 ✅ |
| `trend__dmn_28` | 3.76 ✅ |
| `macd_extended__signal_zscore_50` | 3.57 ✅ |
| `multi_timeframe__4h_atr_pct` | 3.24 ✅ |
| `swing_position__dist_to_high_48` | 3.08 ✅ |
| `volatility__atr_ratio_200` | 2.98 ✅ |
| `volume__obv_change_10` | 2.54 ✅ |
| `macd_extended__hist_energy_20` | 2.51 ✅ |
| `macd_extended__hist_acceleration` | 2.27 ✅ |
| `trend__dmp_28` | 2.23 ✅ |
| `sequence_patterns__same_dir_count_5` | 2.22 ✅ |
| `macd_extended__price_macd_corr_20` | 2.10 ✅ |
| `volume__vol_ratio_100` | 2.07 ✅ |
| `momentum__cci_14` | 1.83 ✅ |
| `multi_timeframe__1d_trend` | 1.79 ✅ |
| `macd_extended__bars_since_hist_flip` | 1.40 ✅ |
| `sequence_patterns__inside_bar_density_20` | 1.32 ✅ |
| `returns__ret_lag_2` | 1.27 ✅ |
| `time__is_asia` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.03794, top_mi=0.1249, max_vif=8.92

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

![joint_returns_ret_lag_2](plots/joint_returns_ret_lag_2.png)

![joint_volume_obv_change_10](plots/joint_volume_obv_change_10.png)

![joint_volume_vol_ratio_100](plots/joint_volume_vol_ratio_100.png)
