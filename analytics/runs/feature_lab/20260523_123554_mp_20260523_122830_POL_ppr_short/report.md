# Feature Lab: mp_20260523_122830_POL_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `POL/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **175**
- After MI top-N: **60**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume__cmf_20` | 0.05056 | 0.0328 |
| 2 | `multi_timeframe__1d_atr_pct` | 0.02026 | 0.0486 |
| 3 | `returns__autocorr_1_50` | 0.01389 | 0.0570 |
| 4 | `regime__ret_kurt_50` | 0.01077 | 0.0378 |
| 5 | `ichimoku__chikou_dist` | 0.00947 | 0.0428 |
| 6 | `swing_position__dist_to_low_8` | 0.00676 | 0.0316 |
| 7 | `time__dom_sin` | 0.00599 | 0.1065 |
| 8 | `returns__logret_lag_3` | 0.00516 | 0.0167 |
| 9 | `volatility__atr_28` | 0.00466 | 0.0377 |
| 10 | `sequence_patterns__close_pos_in_8_range` | 0.00440 | 0.0417 |
| 11 | `returns__autocorr_1_20` | 0.00333 | 0.0350 |
| 12 | `regime__ret_skew_50` | 0.00317 | 0.0536 |
| 13 | `time__is_overlap_eu_us` | 0.00162 | 0.0526 |
| 14 | `multi_timeframe__1d_trend` | 0.00135 | 0.0234 |
| 15 | `macd_extended__price_macd_corr_20` | 0.00105 | 0.0800 |
| 16 | `time__dom_cos` | 0.00086 | 0.0353 |
| 17 | `sequence_patterns__lh_count_20` | 0.00076 | 0.0369 |
| 18 | `swing_position__dist_to_low_240` | 0.00066 | 0.0424 |
| 19 | `sequence_patterns__hl_count_20` | 0.00065 | 0.0226 |
| 20 | `regime__is_strong_trend` | 0.00039 | 0.0305 |
| 21 | `sequence_patterns__lh_count_10` | 0.00034 | 0.0606 |
| 22 | `ichimoku__senkou_a_vs_b` | 0.00021 | 0.0357 |
| 23 | `time__is_friday` | 0.00016 | 0.0335 |
| 24 | `sequence_patterns__is_nr7` | 0.00000 | 0.0408 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `swing_position__dist_to_low_8` | 4.73 ✅ |
| `multi_timeframe__1d_atr_pct` | 4.64 ✅ |
| `sequence_patterns__close_pos_in_8_range` | 4.50 ✅ |
| `multi_timeframe__1d_trend` | 3.26 ✅ |
| `sequence_patterns__lh_count_20` | 2.68 ✅ |
| `ichimoku__chikou_dist` | 2.60 ✅ |
| `volatility__atr_28` | 2.20 ✅ |
| `returns__autocorr_1_50` | 2.10 ✅ |
| `sequence_patterns__lh_count_10` | 1.99 ✅ |
| `sequence_patterns__hl_count_20` | 1.91 ✅ |
| `swing_position__dist_to_low_240` | 1.90 ✅ |
| `returns__autocorr_1_20` | 1.86 ✅ |
| `ichimoku__senkou_a_vs_b` | 1.59 ✅ |
| `regime__ret_skew_50` | 1.44 ✅ |
| `volume__cmf_20` | 1.42 ✅ |
| `regime__ret_kurt_50` | 1.37 ✅ |
| `time__dom_cos` | 1.32 ✅ |
| `returns__logret_lag_3` | 1.26 ✅ |
| `time__dom_sin` | 1.18 ✅ |
| `time__is_overlap_eu_us` | 1.17 ✅ |
| `time__is_friday` | 1.14 ✅ |
| `macd_extended__price_macd_corr_20` | 1.14 ✅ |
| `regime__is_strong_trend` | 1.14 ✅ |
| `sequence_patterns__is_nr7` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.05056, top_mi=0.1065, max_vif=4.73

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

![joint_multi_timeframe_1d_atr_pct](plots/joint_multi_timeframe_1d_atr_pct.png)

![joint_returns_autocorr_1_50](plots/joint_returns_autocorr_1_50.png)

![joint_volume_cmf_20](plots/joint_volume_cmf_20.png)
