# Feature Lab: mp_20260523_122830_XLM_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `XLM/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **224**
- After correlation prune: **189**
- After MI top-N: **60**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time__dom_cos` | 0.01654 | 0.0162 |
| 2 | `trend__adx_28` | 0.01297 | 0.0148 |
| 3 | `multi_timeframe__1d_ema_dist_20` | 0.00858 | 0.2177 |
| 4 | `swing_position__dist_to_low_240` | 0.00729 | 0.0118 |
| 5 | `regime__trend_strength_50` | 0.00637 | 0.0123 |
| 6 | `regime__ret_kurt_50` | 0.00550 | 0.0216 |
| 7 | `macd_extended__hist_energy_20` | 0.00509 | 0.0138 |
| 8 | `swing_position__swing_pos_48` | 0.00442 | 0.0152 |
| 9 | `multi_timeframe__1d_trend` | 0.00423 | 0.2031 |
| 10 | `volatility__atr_ratio_200` | 0.00393 | 0.0165 |
| 11 | `volatility__gk_vol_10` | 0.00372 | 0.0165 |
| 12 | `regime__trend_strength_20` | 0.00335 | 0.0119 |
| 13 | `volatility__bb_width_50` | 0.00302 | 0.0313 |
| 14 | `time__dom_sin` | 0.00295 | 0.0276 |
| 15 | `volume__vol_zscore_100` | 0.00253 | 0.0120 |
| 16 | `swing_position__dist_to_low_120` | 0.00224 | 0.0134 |
| 17 | `returns__autocorr_1_20` | 0.00194 | 0.0127 |
| 18 | `macd_extended__signal_zscore_50` | 0.00172 | 0.0127 |
| 19 | `trend__adx_14` | 0.00148 | 0.0134 |
| 20 | `ichimoku__senkou_a_vs_b` | 0.00141 | 0.0144 |
| 21 | `ichimoku__cloud_thickness` | 0.00138 | 0.0140 |
| 22 | `time__is_sunday` | 0.00123 | 0.0221 |
| 23 | `swing_position__dist_to_high_120` | 0.00070 | 0.0181 |
| 24 | `regime__choppiness_28` | 0.00033 | 0.0195 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__1d_ema_dist_20` | 7.81 ⚠️ |
| `volatility__atr_ratio_200` | 5.86 ⚠️ |
| `regime__trend_strength_50` | 5.20 ⚠️ |
| `multi_timeframe__1d_trend` | 4.97 ✅ |
| `trend__adx_14` | 4.68 ✅ |
| `trend__adx_28` | 4.65 ✅ |
| `macd_extended__signal_zscore_50` | 4.63 ✅ |
| `volatility__bb_width_50` | 4.48 ✅ |
| `macd_extended__hist_energy_20` | 3.42 ✅ |
| `swing_position__swing_pos_48` | 3.40 ✅ |
| `regime__trend_strength_20` | 3.19 ✅ |
| `swing_position__dist_to_high_120` | 3.17 ✅ |
| `swing_position__dist_to_low_120` | 3.15 ✅ |
| `regime__choppiness_28` | 2.55 ✅ |
| `volatility__gk_vol_10` | 2.46 ✅ |
| `ichimoku__senkou_a_vs_b` | 2.09 ✅ |
| `swing_position__dist_to_low_240` | 2.08 ✅ |
| `ichimoku__cloud_thickness` | 1.55 ✅ |
| `volume__vol_zscore_100` | 1.24 ✅ |
| `regime__ret_kurt_50` | 1.19 ✅ |
| `time__dom_cos` | 1.16 ✅ |
| `returns__autocorr_1_20` | 1.15 ✅ |
| `time__is_sunday` | 1.14 ✅ |
| `time__dom_sin` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.01654, top_mi=0.2177, max_vif=7.81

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

![joint_multi_timeframe_1d_ema_dist_20](plots/joint_multi_timeframe_1d_ema_dist_20.png)

![joint_time_dom_cos](plots/joint_time_dom_cos.png)

![joint_trend_adx_28](plots/joint_trend_adx_28.png)
