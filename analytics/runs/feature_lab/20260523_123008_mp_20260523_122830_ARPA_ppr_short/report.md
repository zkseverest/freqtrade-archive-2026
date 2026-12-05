# Feature Lab: mp_20260523_122830_ARPA_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ARPA/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **216**
- After correlation prune: **186**
- After MI top-N: **60**
- After permutation importance: **25**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `returns__cum_ret_5` | 0.04352 | 0.0825 |
| 2 | `sequence_patterns__inside_bar_density_20` | 0.02077 | 0.0922 |
| 3 | `regime__ret_skew_50` | 0.01841 | 0.0889 |
| 4 | `volatility__bb_width_20` | 0.01234 | 0.0333 |
| 5 | `macd_extended__price_macd_corr_20` | 0.01185 | 0.0544 |
| 6 | `macd_extended__bars_since_hist_flip` | 0.01132 | 0.0443 |
| 7 | `returns__ret_lag_13` | 0.00810 | 0.0489 |
| 8 | `sequence_patterns__dir_signature_8` | 0.00722 | 0.0707 |
| 9 | `time__dow_cos` | 0.00709 | 0.0461 |
| 10 | `volume__obv` | 0.00702 | 0.1008 |
| 11 | `trend__dmn_28` | 0.00644 | 0.0431 |
| 12 | `sequence_patterns__bullish_share_3` | 0.00601 | 0.0813 |
| 13 | `momentum__cci_14` | 0.00593 | 0.0720 |
| 14 | `time__is_overlap_eu_us` | 0.00565 | 0.0725 |
| 15 | `ichimoku__price_vs_kijun` | 0.00526 | 0.0397 |
| 16 | `swing_position__dist_to_high_24` | 0.00439 | 0.0399 |
| 17 | `multi_timeframe__4h_atr_pct` | 0.00422 | 0.0722 |
| 18 | `trend__ema_dist_10` | 0.00414 | 0.0723 |
| 19 | `macd_extended__divergence_10` | 0.00360 | 0.0382 |
| 20 | `microstructure__true_range_rel` | 0.00351 | 0.0463 |
| 21 | `sequence_patterns__bullish_share_8` | 0.00347 | 0.0294 |
| 22 | `swing_position__swing_pos_240` | 0.00320 | 0.0331 |
| 23 | `sequence_patterns__same_dir_count_5` | 0.00278 | 0.0593 |
| 24 | `sequence_patterns__same_dir_count_3` | 0.00237 | 0.0750 |
| 25 | `sequence_patterns__hl_count_10` | 0.00221 | 0.0286 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `trend__ema_dist_10` | 8.56 ⚠️ |
| `ichimoku__price_vs_kijun` | 7.92 ⚠️ |
| `sequence_patterns__bullish_share_3` | 7.79 ⚠️ |
| `swing_position__dist_to_high_24` | 7.42 ⚠️ |
| `sequence_patterns__same_dir_count_3` | 7.39 ⚠️ |
| `sequence_patterns__bullish_share_8` | 7.13 ⚠️ |
| `returns__cum_ret_5` | 4.96 ✅ |
| `sequence_patterns__same_dir_count_5` | 4.17 ✅ |
| `sequence_patterns__dir_signature_8` | 3.73 ✅ |
| `volatility__bb_width_20` | 2.48 ✅ |
| `trend__dmn_28` | 2.32 ✅ |
| `sequence_patterns__hl_count_10` | 2.18 ✅ |
| `momentum__cci_14` | 2.17 ✅ |
| `microstructure__true_range_rel` | 2.09 ✅ |
| `swing_position__swing_pos_240` | 1.66 ✅ |
| `multi_timeframe__4h_atr_pct` | 1.65 ✅ |
| `macd_extended__price_macd_corr_20` | 1.51 ✅ |
| `macd_extended__bars_since_hist_flip` | 1.35 ✅ |
| `macd_extended__divergence_10` | 1.29 ✅ |
| `regime__ret_skew_50` | 1.28 ✅ |
| `returns__ret_lag_13` | 1.24 ✅ |
| `volume__obv` | 1.23 ✅ |
| `time__is_overlap_eu_us` | 1.18 ✅ |
| `sequence_patterns__inside_bar_density_20` | 1.17 ✅ |
| `time__dow_cos` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=25, top_perm=0.04352, top_mi=0.1008, max_vif=8.56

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

![joint_regime_ret_skew_50](plots/joint_regime_ret_skew_50.png)

![joint_returns_cum_ret_5](plots/joint_returns_cum_ret_5.png)

![joint_sequence_patterns_inside_bar_density_20](plots/joint_sequence_patterns_inside_bar_density_20.png)
