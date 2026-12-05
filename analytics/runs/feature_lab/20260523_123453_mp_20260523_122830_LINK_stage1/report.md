# Feature Lab: mp_20260523_122830_LINK_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `LINK/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **225**
- After correlation prune: **189**
- After MI top-N: **60**
- After permutation importance: **18**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume__obv_change_50` | 0.01364 | 0.0127 |
| 2 | `time__dom_sin` | 0.00918 | 0.0168 |
| 3 | `multi_timeframe__1d_ema_dist_20` | 0.00676 | 0.1941 |
| 4 | `regime__ret_skew_50` | 0.00569 | 0.0435 |
| 5 | `volatility__realized_vol_60` | 0.00552 | 0.0726 |
| 6 | `regime__hurst_50` | 0.00461 | 0.0261 |
| 7 | `multi_timeframe__4h_rsi_14` | 0.00443 | 0.4179 |
| 8 | `momentum__cci_21` | 0.00322 | 0.0115 |
| 9 | `volume__obv_change_10` | 0.00280 | 0.0177 |
| 10 | `time__dow_sin` | 0.00215 | 0.0249 |
| 11 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00112 | 0.0131 |
| 12 | `microstructure__cvd_change_20` | 0.00064 | 0.0119 |
| 13 | `microstructure__body_ratio` | 0.00053 | 0.0228 |
| 14 | `macd_extended__divergence_5` | 0.00049 | 0.0189 |
| 15 | `sequence_patterns__bullish_share_5` | 0.00046 | 0.0140 |
| 16 | `trend__macd_signal` | 0.00032 | 0.0157 |
| 17 | `trend__supertrend_dir` | 0.00029 | 0.0138 |
| 18 | `sequence_patterns__is_wr7` | 0.00001 | 0.0147 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__4h_rsi_14` | 4.16 ✅ |
| `trend__macd_signal` | 3.92 ✅ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 2.52 ✅ |
| `multi_timeframe__1d_ema_dist_20` | 2.51 ✅ |
| `microstructure__cvd_change_20` | 2.23 ✅ |
| `momentum__cci_21` | 1.78 ✅ |
| `trend__supertrend_dir` | 1.75 ✅ |
| `volatility__realized_vol_60` | 1.51 ✅ |
| `regime__ret_skew_50` | 1.23 ✅ |
| `sequence_patterns__bullish_share_5` | 1.20 ✅ |
| `time__dow_sin` | 1.18 ✅ |
| `regime__hurst_50` | 1.10 ✅ |
| `time__dom_sin` | 1.08 ✅ |
| `sequence_patterns__is_wr7` | 1.05 ✅ |
| `microstructure__body_ratio` | 1.05 ✅ |
| `volume__obv_change_10` | 1.01 ✅ |
| `macd_extended__divergence_5` | 1.01 ✅ |
| `volume__obv_change_50` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=18, top_perm=0.01364, top_mi=0.4179, max_vif=4.16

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

![joint_time_dom_sin](plots/joint_time_dom_sin.png)

![joint_volume_obv_change_50](plots/joint_volume_obv_change_50.png)
