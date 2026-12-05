# Feature Lab: mp_20260523_122830_FIL_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `FIL/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **220**
- After correlation prune: **185**
- After MI top-N: **60**
- After permutation importance: **23**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `returns__logret_lag_8` | 0.02761 | 0.0494 |
| 2 | `volatility__realized_vol_30` | 0.01579 | 0.0714 |
| 3 | `momentum__stoch_d_9` | 0.01024 | 0.0452 |
| 4 | `returns__ret_lag_1` | 0.00887 | 0.0817 |
| 5 | `swing_position__dist_to_high_16` | 0.00860 | 0.0514 |
| 6 | `microstructure__body_ratio` | 0.00782 | 0.0398 |
| 7 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00594 | 0.0323 |
| 8 | `volume__cmf_20` | 0.00582 | 0.0669 |
| 9 | `multi_timeframe__1d_trend` | 0.00501 | 0.0450 |
| 10 | `multi_timeframe__4h_rsi_14` | 0.00471 | 0.0534 |
| 11 | `sequence_patterns__bullish_share_3` | 0.00424 | 0.0859 |
| 12 | `sequence_patterns__dir_signature_4` | 0.00410 | 0.0428 |
| 13 | `time__hours_to_friday_8utc` | 0.00355 | 0.0558 |
| 14 | `volatility__bb_width_50` | 0.00312 | 0.0349 |
| 15 | `volume__obv` | 0.00265 | 0.0386 |
| 16 | `trend__macd` | 0.00233 | 0.0492 |
| 17 | `sequence_patterns__lh_count_10` | 0.00216 | 0.0395 |
| 18 | `time__hour_sin` | 0.00127 | 0.0325 |
| 19 | `sequence_patterns__hh_count_5` | 0.00113 | 0.0660 |
| 20 | `sequence_patterns__inside_bar_density_10` | 0.00105 | 0.0466 |
| 21 | `macd_extended__price_macd_corr_20` | 0.00104 | 0.0470 |
| 22 | `swing_position__swing_pos_240` | 0.00095 | 0.0555 |
| 23 | `sequence_patterns__hh_count_10` | 0.00075 | 0.0510 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `sequence_patterns__lh_count_10` | 7.50 ⚠️ |
| `sequence_patterns__hh_count_10` | 6.82 ⚠️ |
| `multi_timeframe__4h_rsi_14` | 6.03 ⚠️ |
| `trend__macd` | 4.64 ✅ |
| `momentum__stoch_d_9` | 3.54 ✅ |
| `swing_position__swing_pos_240` | 3.49 ✅ |
| `volatility__realized_vol_30` | 3.01 ✅ |
| `volatility__bb_width_50` | 2.80 ✅ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 2.31 ✅ |
| `sequence_patterns__hh_count_5` | 2.25 ✅ |
| `swing_position__dist_to_high_16` | 2.11 ✅ |
| `volume__cmf_20` | 1.77 ✅ |
| `sequence_patterns__dir_signature_4` | 1.68 ✅ |
| `sequence_patterns__inside_bar_density_10` | 1.58 ✅ |
| `volume__obv` | 1.51 ✅ |
| `multi_timeframe__1d_trend` | 1.46 ✅ |
| `returns__ret_lag_1` | 1.29 ✅ |
| `returns__logret_lag_8` | 1.28 ✅ |
| `sequence_patterns__bullish_share_3` | 1.27 ✅ |
| `macd_extended__price_macd_corr_20` | 1.26 ✅ |
| `microstructure__body_ratio` | 1.22 ✅ |
| `time__hours_to_friday_8utc` | 1.14 ✅ |
| `time__hour_sin` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=23, top_perm=0.02761, top_mi=0.0859, max_vif=7.50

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

![joint_momentum_stoch_d_9](plots/joint_momentum_stoch_d_9.png)

![joint_returns_logret_lag_8](plots/joint_returns_logret_lag_8.png)

![joint_volatility_realized_vol_30](plots/joint_volatility_realized_vol_30.png)
