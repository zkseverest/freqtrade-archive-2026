# Feature Lab: mp_20260523_122830_LTC_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `LTC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **225**
- After correlation prune: **185**
- After MI top-N: **60**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `returns__autocorr_1_50` | 0.01615 | 0.0230 |
| 2 | `volume__obv` | 0.01453 | 0.0427 |
| 3 | `multi_timeframe__4h_atr_pct` | 0.00892 | 0.4059 |
| 4 | `multi_timeframe__1d_trend` | 0.00538 | 0.2060 |
| 5 | `momentum__stoch_d_9` | 0.00512 | 0.0170 |
| 6 | `momentum__cci_28` | 0.00487 | 0.0145 |
| 7 | `trend__dmn_14` | 0.00383 | 0.0104 |
| 8 | `volume__obv_change_50` | 0.00380 | 0.0112 |
| 9 | `regime__ret_skew_50` | 0.00348 | 0.0315 |
| 10 | `macd_extended__hist_velocity` | 0.00343 | 0.0118 |
| 11 | `swing_position__swing_pos_240` | 0.00211 | 0.0185 |
| 12 | `regime__trend_strength_100` | 0.00210 | 0.0196 |
| 13 | `volatility__realized_vol_60` | 0.00111 | 0.0702 |
| 14 | `ichimoku__tk_spread` | 0.00106 | 0.0108 |
| 15 | `swing_position__dist_to_high_240` | 0.00092 | 0.0103 |
| 16 | `momentum__cci_21` | 0.00060 | 0.0191 |
| 17 | `macd_extended__hist_energy_20` | 0.00053 | 0.0109 |
| 18 | `sequence_patterns__is_outside_bar` | 0.00031 | 0.0099 |
| 19 | `sequence_patterns__lh_count_10` | 0.00023 | 0.0106 |
| 20 | `multi_timeframe__4h_adx` | 0.00019 | 0.4033 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__4h_atr_pct` | 7.16 ⚠️ |
| `volatility__realized_vol_60` | 6.69 ⚠️ |
| `momentum__cci_28` | 4.70 ✅ |
| `momentum__cci_21` | 4.54 ✅ |
| `swing_position__swing_pos_240` | 3.31 ✅ |
| `trend__dmn_14` | 3.03 ✅ |
| `macd_extended__hist_energy_20` | 2.99 ✅ |
| `regime__trend_strength_100` | 2.80 ✅ |
| `momentum__stoch_d_9` | 2.30 ✅ |
| `swing_position__dist_to_high_240` | 2.29 ✅ |
| `sequence_patterns__lh_count_10` | 2.13 ✅ |
| `ichimoku__tk_spread` | 1.90 ✅ |
| `multi_timeframe__1d_trend` | 1.65 ✅ |
| `volume__obv` | 1.48 ✅ |
| `multi_timeframe__4h_adx` | 1.48 ✅ |
| `regime__ret_skew_50` | 1.33 ✅ |
| `returns__autocorr_1_50` | 1.26 ✅ |
| `macd_extended__hist_velocity` | 1.22 ✅ |
| `sequence_patterns__is_outside_bar` | 1.02 ✅ |
| `volume__obv_change_50` | 1.00 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.01615, top_mi=0.4059, max_vif=7.16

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

![joint_multi_timeframe_4h_atr_pct](plots/joint_multi_timeframe_4h_atr_pct.png)

![joint_returns_autocorr_1_50](plots/joint_returns_autocorr_1_50.png)

![joint_volume_obv](plots/joint_volume_obv.png)
