# Feature Lab: mp_20260523_122830_DASH_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `DASH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **220**
- After correlation prune: **184**
- After MI top-N: **60**
- After permutation importance: **21**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `trend__macd_hist` | 0.03130 | 0.0812 |
| 2 | `returns__cum_ret_3` | 0.03119 | 0.0578 |
| 3 | `regime__choppiness_28` | 0.02498 | 0.0360 |
| 4 | `volume__cmf_50` | 0.02177 | 0.0355 |
| 5 | `microstructure__vwap_dist_24` | 0.01211 | 0.0309 |
| 6 | `momentum__willr_28` | 0.01111 | 0.0417 |
| 7 | `sequence_patterns__ll_count_10` | 0.01055 | 0.0338 |
| 8 | `swing_position__dist_to_low_240` | 0.00951 | 0.0669 |
| 9 | `volume__cmf_20` | 0.00757 | 0.0428 |
| 10 | `sequence_patterns__close_pos_in_5_range` | 0.00730 | 0.0359 |
| 11 | `swing_position__dist_to_low_120` | 0.00667 | 0.0311 |
| 12 | `macd_extended__bars_since_hist_flip` | 0.00495 | 0.0988 |
| 13 | `momentum__stoch_d_14` | 0.00450 | 0.0845 |
| 14 | `multi_timeframe__1d_trend` | 0.00392 | 0.0316 |
| 15 | `sequence_patterns__ll_count_20` | 0.00387 | 0.0488 |
| 16 | `regime__hurst_50` | 0.00328 | 0.0423 |
| 17 | `multi_timeframe__4h_rsi_14` | 0.00306 | 0.0491 |
| 18 | `returns__cum_ret_50` | 0.00248 | 0.0411 |
| 19 | `multi_timeframe__4h_trend` | 0.00202 | 0.0312 |
| 20 | `returns__cum_ret_5` | 0.00188 | 0.0330 |
| 21 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00177 | 0.0453 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__4h_trend` | 7.87 ⚠️ |
| `microstructure__vwap_dist_24` | 7.54 ⚠️ |
| `momentum__willr_28` | 6.46 ⚠️ |
| `multi_timeframe__4h_rsi_14` | 5.27 ⚠️ |
| `trend__macd_hist` | 5.01 ⚠️ |
| `momentum__stoch_d_14` | 5.00 ✅ |
| `returns__cum_ret_50` | 4.96 ✅ |
| `sequence_patterns__ll_count_20` | 3.50 ✅ |
| `swing_position__dist_to_low_120` | 3.39 ✅ |
| `returns__cum_ret_5` | 3.18 ✅ |
| `volume__cmf_20` | 2.90 ✅ |
| `swing_position__dist_to_low_240` | 2.82 ✅ |
| `sequence_patterns__ll_count_10` | 2.64 ✅ |
| `returns__cum_ret_3` | 2.64 ✅ |
| `multi_timeframe__1d_trend` | 2.51 ✅ |
| `volume__cmf_50` | 2.48 ✅ |
| `sequence_patterns__close_pos_in_5_range` | 2.18 ✅ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 1.55 ✅ |
| `regime__choppiness_28` | 1.43 ✅ |
| `regime__hurst_50` | 1.27 ✅ |
| `macd_extended__bars_since_hist_flip` | 1.23 ✅ |

## Decision

**MODEL_LAB** — final=21, top_perm=0.03130, top_mi=0.0988, max_vif=7.87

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

![joint_regime_choppiness_28](plots/joint_regime_choppiness_28.png)

![joint_returns_cum_ret_3](plots/joint_returns_cum_ret_3.png)

![joint_trend_macd_hist](plots/joint_trend_macd_hist.png)
