# Feature Lab: mp_20260523_122830_SOL_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `SOL/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **225**
- After correlation prune: **185**
- After MI top-N: **60**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume__obv` | 0.05360 | 0.0179 |
| 2 | `regime__ret_kurt_50` | 0.01950 | 0.0505 |
| 3 | `multi_timeframe__4h_adx` | 0.01514 | 0.4301 |
| 4 | `volatility__realized_vol_60` | 0.01479 | 0.0618 |
| 5 | `time__dom_cos` | 0.01371 | 0.0186 |
| 6 | `regime__ret_skew_50` | 0.01102 | 0.0364 |
| 7 | `returns__autocorr_1_50` | 0.00979 | 0.0129 |
| 8 | `volatility__realized_vol_30` | 0.00458 | 0.0465 |
| 9 | `volatility__realized_vol_10` | 0.00377 | 0.0209 |
| 10 | `multi_timeframe__1d_ema_dist_20` | 0.00297 | 0.2153 |
| 11 | `macd_extended__macd_zscore_50` | 0.00291 | 0.0152 |
| 12 | `momentum__cci_21` | 0.00285 | 0.0163 |
| 13 | `time__dow_sin` | 0.00278 | 0.0141 |
| 14 | `trend__macd` | 0.00226 | 0.0188 |
| 15 | `volatility__bb_width_20` | 0.00216 | 0.0189 |
| 16 | `macd_extended__price_macd_corr_20` | 0.00216 | 0.0180 |
| 17 | `volume__obv_change_50` | 0.00207 | 0.0167 |
| 18 | `swing_position__dist_to_high_120` | 0.00192 | 0.0137 |
| 19 | `volatility__bb_width_50` | 0.00175 | 0.0255 |
| 20 | `multi_timeframe__4h_rsi_14` | 0.00158 | 0.4316 |
| 21 | `sequence_patterns__range_expansion_10_50` | 0.00101 | 0.0141 |
| 22 | `macd_extended__bars_since_hist_flip` | 0.00070 | 0.0114 |
| 23 | `returns__zscore_100` | 0.00067 | 0.0141 |
| 24 | `time__dom_sin` | 0.00062 | 0.0212 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__4h_rsi_14` | 8.99 ⚠️ |
| `returns__zscore_100` | 7.34 ⚠️ |
| `volatility__realized_vol_30` | 6.76 ⚠️ |
| `macd_extended__macd_zscore_50` | 6.65 ⚠️ |
| `volatility__realized_vol_60` | 5.27 ⚠️ |
| `volatility__realized_vol_10` | 5.19 ⚠️ |
| `trend__macd` | 4.70 ✅ |
| `volatility__bb_width_20` | 3.99 ✅ |
| `swing_position__dist_to_high_120` | 3.79 ✅ |
| `sequence_patterns__range_expansion_10_50` | 3.25 ✅ |
| `volatility__bb_width_50` | 3.08 ✅ |
| `momentum__cci_21` | 2.54 ✅ |
| `multi_timeframe__1d_ema_dist_20` | 2.40 ✅ |
| `macd_extended__price_macd_corr_20` | 1.86 ✅ |
| `regime__ret_skew_50` | 1.36 ✅ |
| `multi_timeframe__4h_adx` | 1.32 ✅ |
| `regime__ret_kurt_50` | 1.28 ✅ |
| `returns__autocorr_1_50` | 1.22 ✅ |
| `time__dow_sin` | 1.21 ✅ |
| `volume__obv` | 1.21 ✅ |
| `macd_extended__bars_since_hist_flip` | 1.13 ✅ |
| `time__dom_cos` | 1.08 ✅ |
| `time__dom_sin` | 1.04 ✅ |
| `volume__obv_change_50` | 1.00 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.05360, top_mi=0.4316, max_vif=8.99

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

![joint_multi_timeframe_4h_adx](plots/joint_multi_timeframe_4h_adx.png)

![joint_regime_ret_kurt_50](plots/joint_regime_ret_kurt_50.png)

![joint_volume_obv](plots/joint_volume_obv.png)
