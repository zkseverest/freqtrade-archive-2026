# Feature Lab: mp_20260523_122830_SOL_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `SOL/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **174**
- After MI top-N: **60**
- After permutation importance: **22**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume__obv` | 0.05206 | 0.0380 |
| 2 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.03083 | 0.0476 |
| 3 | `microstructure__open_position` | 0.02110 | 0.0570 |
| 4 | `regime__ret_kurt_50` | 0.01525 | 0.0378 |
| 5 | `macd_extended__price_macd_corr_20` | 0.01352 | 0.0202 |
| 6 | `volatility__atr_ratio_200` | 0.01318 | 0.0449 |
| 7 | `returns__autocorr_1_20` | 0.00878 | 0.0379 |
| 8 | `microstructure__body_ratio` | 0.00637 | 0.0477 |
| 9 | `regime__trend_strength_20` | 0.00566 | 0.0735 |
| 10 | `swing_position__swing_pos_240` | 0.00452 | 0.0535 |
| 11 | `volume__cmf_50` | 0.00415 | 0.0800 |
| 12 | `multi_timeframe__1d_atr_pct` | 0.00400 | 0.0532 |
| 13 | `trend__ema_spread_50_200` | 0.00381 | 0.0371 |
| 14 | `volatility__bb_width_50` | 0.00336 | 0.0477 |
| 15 | `regime__trend_strength_50` | 0.00320 | 0.0310 |
| 16 | `sequence_patterns__hl_count_5` | 0.00272 | 0.1479 |
| 17 | `sequence_patterns__close_pos_in_3_range` | 0.00203 | 0.0469 |
| 18 | `trend__adx_28` | 0.00172 | 0.0602 |
| 19 | `ichimoku__chikou_vs_cloud_top_26` | 0.00118 | 0.0322 |
| 20 | `returns__zscore_20` | 0.00094 | 0.0295 |
| 21 | `time__dom_cos` | 0.00079 | 0.0772 |
| 22 | `time__is_weekend` | 0.00066 | 0.0332 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `regime__trend_strength_50` | 7.12 ⚠️ |
| `trend__ema_spread_50_200` | 6.61 ⚠️ |
| `volatility__atr_ratio_200` | 6.12 ⚠️ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 5.39 ⚠️ |
| `swing_position__swing_pos_240` | 5.20 ⚠️ |
| `ichimoku__chikou_vs_cloud_top_26` | 4.95 ✅ |
| `regime__trend_strength_20` | 4.04 ✅ |
| `volatility__bb_width_50` | 3.70 ✅ |
| `returns__zscore_20` | 3.07 ✅ |
| `multi_timeframe__1d_atr_pct` | 2.77 ✅ |
| `microstructure__body_ratio` | 2.49 ✅ |
| `trend__adx_28` | 2.10 ✅ |
| `microstructure__open_position` | 1.94 ✅ |
| `sequence_patterns__close_pos_in_3_range` | 1.78 ✅ |
| `volume__cmf_50` | 1.74 ✅ |
| `time__is_weekend` | 1.40 ✅ |
| `sequence_patterns__hl_count_5` | 1.27 ✅ |
| `time__dom_cos` | 1.25 ✅ |
| `volume__obv` | 1.19 ✅ |
| `macd_extended__price_macd_corr_20` | 1.12 ✅ |
| `regime__ret_kurt_50` | 1.11 ✅ |
| `returns__autocorr_1_20` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=22, top_perm=0.05206, top_mi=0.1479, max_vif=7.12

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

![joint_microstructure_open_position](plots/joint_microstructure_open_position.png)

![joint_multi_timeframe_1d_vs_1h_atr_ratio](plots/joint_multi_timeframe_1d_vs_1h_atr_ratio.png)

![joint_volume_obv](plots/joint_volume_obv.png)
