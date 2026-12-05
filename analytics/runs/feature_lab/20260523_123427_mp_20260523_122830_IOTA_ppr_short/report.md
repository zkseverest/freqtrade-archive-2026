# Feature Lab: mp_20260523_122830_IOTA_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `IOTA/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **179**
- After MI top-N: **60**
- After permutation importance: **22**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `swing_position__swing_pos_120` | 0.05763 | 0.0948 |
| 2 | `trend__adx_28` | 0.02258 | 0.0246 |
| 3 | `swing_position__dist_to_high_8` | 0.02195 | 0.0549 |
| 4 | `microstructure__cvd_change_50` | 0.01596 | 0.0326 |
| 5 | `macd_extended__bars_since_macd_zero_cross` | 0.01030 | 0.0229 |
| 6 | `microstructure__cvd_change_20` | 0.00820 | 0.0293 |
| 7 | `volatility__gk_vol_30` | 0.00750 | 0.0753 |
| 8 | `ichimoku__cloud_thickness` | 0.00721 | 0.0277 |
| 9 | `microstructure__upper_wick_ratio` | 0.00710 | 0.0300 |
| 10 | `time__dom_sin` | 0.00643 | 0.0269 |
| 11 | `swing_position__dist_to_low_48` | 0.00504 | 0.0457 |
| 12 | `sequence_patterns__hh_count_20` | 0.00503 | 0.0718 |
| 13 | `ichimoku__senkou_a_vs_b` | 0.00443 | 0.0405 |
| 14 | `sequence_patterns__close_pos_in_3_range` | 0.00412 | 0.0203 |
| 15 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00409 | 0.0653 |
| 16 | `macd_extended__signal_zscore_50` | 0.00349 | 0.0390 |
| 17 | `volatility__realized_vol_60` | 0.00334 | 0.0974 |
| 18 | `trend__macd` | 0.00214 | 0.0448 |
| 19 | `multi_timeframe__1d_trend` | 0.00186 | 0.0307 |
| 20 | `momentum__stoch_d_9` | 0.00174 | 0.0220 |
| 21 | `time__hour_cos` | 0.00064 | 0.0300 |
| 22 | `volume__cmf_20` | 0.00057 | 0.0535 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `trend__macd` | 7.93 ⚠️ |
| `macd_extended__signal_zscore_50` | 6.22 ⚠️ |
| `swing_position__swing_pos_120` | 4.54 ✅ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 3.70 ✅ |
| `volatility__gk_vol_30` | 3.65 ✅ |
| `momentum__stoch_d_9` | 3.24 ✅ |
| `swing_position__dist_to_high_8` | 2.88 ✅ |
| `microstructure__cvd_change_50` | 2.71 ✅ |
| `volatility__realized_vol_60` | 2.71 ✅ |
| `microstructure__cvd_change_20` | 2.60 ✅ |
| `swing_position__dist_to_low_48` | 2.36 ✅ |
| `sequence_patterns__hh_count_20` | 2.25 ✅ |
| `ichimoku__senkou_a_vs_b` | 2.19 ✅ |
| `volume__cmf_20` | 1.88 ✅ |
| `multi_timeframe__1d_trend` | 1.85 ✅ |
| `trend__adx_28` | 1.82 ✅ |
| `macd_extended__bars_since_macd_zero_cross` | 1.59 ✅ |
| `ichimoku__cloud_thickness` | 1.47 ✅ |
| `sequence_patterns__close_pos_in_3_range` | 1.29 ✅ |
| `time__hour_cos` | 1.18 ✅ |
| `time__dom_sin` | 1.15 ✅ |
| `microstructure__upper_wick_ratio` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=22, top_perm=0.05763, top_mi=0.0974, max_vif=7.93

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

![joint_swing_position_dist_to_high_8](plots/joint_swing_position_dist_to_high_8.png)

![joint_swing_position_swing_pos_120](plots/joint_swing_position_swing_pos_120.png)

![joint_trend_adx_28](plots/joint_trend_adx_28.png)
