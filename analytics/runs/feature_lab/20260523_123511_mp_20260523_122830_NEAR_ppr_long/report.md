# Feature Lab: mp_20260523_122830_NEAR_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `NEAR/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **220**
- After correlation prune: **174**
- After MI top-N: **60**
- After permutation importance: **23**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `regime__choppiness_14` | 0.02501 | 0.0226 |
| 2 | `regime__ret_kurt_50` | 0.02474 | 0.0393 |
| 3 | `sequence_patterns__range_expansion_5_20` | 0.02374 | 0.0545 |
| 4 | `volatility__bb_width_20` | 0.01184 | 0.0992 |
| 5 | `time__dom_cos` | 0.01004 | 0.0402 |
| 6 | `regime__ret_skew_50` | 0.00962 | 0.0554 |
| 7 | `momentum__rsi_7` | 0.00743 | 0.0377 |
| 8 | `returns__ret_lag_5` | 0.00738 | 0.0279 |
| 9 | `volume__cmf_20` | 0.00648 | 0.0606 |
| 10 | `sequence_patterns__lh_count_20` | 0.00593 | 0.0425 |
| 11 | `macd_extended__macd_zscore_50` | 0.00517 | 0.0278 |
| 12 | `volume__mfi_28` | 0.00472 | 0.0324 |
| 13 | `microstructure__vwap_dist_24` | 0.00346 | 0.0394 |
| 14 | `sequence_patterns__ll_count_20` | 0.00327 | 0.0781 |
| 15 | `multi_timeframe__4h_ema_dist_50` | 0.00326 | 0.0779 |
| 16 | `multi_timeframe__1d_atr_pct` | 0.00288 | 0.0448 |
| 17 | `ichimoku__chikou_vs_cloud_top_26` | 0.00237 | 0.0715 |
| 18 | `swing_position__dist_to_low_8` | 0.00214 | 0.0359 |
| 19 | `momentum__cci_14` | 0.00203 | 0.0269 |
| 20 | `time__hour_sin` | 0.00138 | 0.0366 |
| 21 | `momentum__roc_10` | 0.00119 | 0.0611 |
| 22 | `volume__cmf_50` | 0.00107 | 0.0405 |
| 23 | `sequence_patterns__inside_bar_density_10` | 0.00049 | 0.0242 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `momentum__rsi_7` | 8.22 ⚠️ |
| `microstructure__vwap_dist_24` | 8.13 ⚠️ |
| `macd_extended__macd_zscore_50` | 5.74 ⚠️ |
| `swing_position__dist_to_low_8` | 5.12 ⚠️ |
| `momentum__roc_10` | 4.96 ✅ |
| `ichimoku__chikou_vs_cloud_top_26` | 4.95 ✅ |
| `multi_timeframe__4h_ema_dist_50` | 4.76 ✅ |
| `sequence_patterns__lh_count_20` | 3.57 ✅ |
| `sequence_patterns__ll_count_20` | 3.20 ✅ |
| `regime__choppiness_14` | 2.74 ✅ |
| `volume__cmf_50` | 2.67 ✅ |
| `volume__cmf_20` | 2.62 ✅ |
| `volume__mfi_28` | 2.56 ✅ |
| `multi_timeframe__1d_atr_pct` | 2.44 ✅ |
| `momentum__cci_14` | 2.38 ✅ |
| `volatility__bb_width_20` | 2.10 ✅ |
| `sequence_patterns__range_expansion_5_20` | 1.62 ✅ |
| `sequence_patterns__inside_bar_density_10` | 1.61 ✅ |
| `returns__ret_lag_5` | 1.47 ✅ |
| `regime__ret_skew_50` | 1.40 ✅ |
| `time__dom_cos` | 1.32 ✅ |
| `time__hour_sin` | 1.26 ✅ |
| `regime__ret_kurt_50` | 1.17 ✅ |

## Decision

**MODEL_LAB** — final=23, top_perm=0.02501, top_mi=0.0992, max_vif=8.22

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

![joint_regime_choppiness_14](plots/joint_regime_choppiness_14.png)

![joint_regime_ret_kurt_50](plots/joint_regime_ret_kurt_50.png)

![joint_sequence_patterns_range_expansion_5_20](plots/joint_sequence_patterns_range_expansion_5_20.png)
