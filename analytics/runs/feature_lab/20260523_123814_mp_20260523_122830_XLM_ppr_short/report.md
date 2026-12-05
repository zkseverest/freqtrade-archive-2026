# Feature Lab: mp_20260523_122830_XLM_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `XLM/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **218**
- After correlation prune: **169**
- After MI top-N: **60**
- After permutation importance: **23**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume__cmf_20` | 0.01539 | 0.0339 |
| 2 | `swing_position__swing_pos_120` | 0.01091 | 0.0308 |
| 3 | `swing_position__dist_to_high_48` | 0.00988 | 0.0516 |
| 4 | `time__dom_sin` | 0.00940 | 0.0299 |
| 5 | `macd_extended__bars_since_macd_zero_cross` | 0.00577 | 0.0365 |
| 6 | `ichimoku__senkou_a_vs_b` | 0.00552 | 0.0366 |
| 7 | `returns__ret_lag_2` | 0.00496 | 0.0498 |
| 8 | `multi_timeframe__1d_trend` | 0.00325 | 0.0592 |
| 9 | `sequence_patterns__dir_signature_4` | 0.00317 | 0.0342 |
| 10 | `microstructure__vwap_dist_24` | 0.00252 | 0.0787 |
| 11 | `sequence_patterns__is_wr4` | 0.00229 | 0.0206 |
| 12 | `volume__mfi_14` | 0.00208 | 0.0467 |
| 13 | `volatility__realized_vol_10` | 0.00180 | 0.0242 |
| 14 | `volatility__bb_width_50` | 0.00121 | 0.0264 |
| 15 | `multi_timeframe__1d_atr_pct` | 0.00087 | 0.0222 |
| 16 | `ichimoku__chikou_above_price` | 0.00078 | 0.0820 |
| 17 | `trend__adx_28` | 0.00074 | 0.0630 |
| 18 | `trend__supertrend_dir` | 0.00048 | 0.0977 |
| 19 | `volatility__atr_ratio_200` | 0.00040 | 0.0236 |
| 20 | `ichimoku__price_vs_cloud` | 0.00022 | 0.0221 |
| 21 | `sequence_patterns__is_nr7` | 0.00013 | 0.0667 |
| 22 | `returns__zscore_100` | 0.00011 | 0.0341 |
| 23 | `time__is_europe` | 0.00009 | 0.0437 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns__zscore_100` | 8.21 ⚠️ |
| `swing_position__swing_pos_120` | 6.71 ⚠️ |
| `volatility__atr_ratio_200` | 6.46 ⚠️ |
| `volatility__bb_width_50` | 5.10 ⚠️ |
| `ichimoku__price_vs_cloud` | 4.81 ✅ |
| `volatility__realized_vol_10` | 4.26 ✅ |
| `microstructure__vwap_dist_24` | 3.64 ✅ |
| `swing_position__dist_to_high_48` | 3.37 ✅ |
| `ichimoku__chikou_above_price` | 2.87 ✅ |
| `trend__supertrend_dir` | 2.74 ✅ |
| `ichimoku__senkou_a_vs_b` | 2.66 ✅ |
| `trend__adx_28` | 2.54 ✅ |
| `volume__mfi_14` | 2.52 ✅ |
| `multi_timeframe__1d_atr_pct` | 2.50 ✅ |
| `volume__cmf_20` | 1.70 ✅ |
| `macd_extended__bars_since_macd_zero_cross` | 1.68 ✅ |
| `returns__ret_lag_2` | 1.29 ✅ |
| `time__dom_sin` | 1.22 ✅ |
| `multi_timeframe__1d_trend` | 1.22 ✅ |
| `sequence_patterns__is_wr4` | 1.18 ✅ |
| `sequence_patterns__dir_signature_4` | 1.16 ✅ |
| `sequence_patterns__is_nr7` | 1.15 ✅ |
| `time__is_europe` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=23, top_perm=0.01539, top_mi=0.0977, max_vif=8.21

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

![joint_swing_position_dist_to_high_48](plots/joint_swing_position_dist_to_high_48.png)

![joint_swing_position_swing_pos_120](plots/joint_swing_position_swing_pos_120.png)

![joint_volume_cmf_20](plots/joint_volume_cmf_20.png)
