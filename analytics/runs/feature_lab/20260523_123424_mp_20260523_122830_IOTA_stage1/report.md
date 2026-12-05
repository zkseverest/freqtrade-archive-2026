# Feature Lab: mp_20260523_122830_IOTA_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `IOTA/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **225**
- After correlation prune: **195**
- After MI top-N: **60**
- After permutation importance: **16**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `multi_timeframe__4h_price_vs_ema200` | 0.01000 | 0.4016 |
| 2 | `multi_timeframe__4h_rsi_14` | 0.00826 | 0.4162 |
| 3 | `time__dom_sin` | 0.00411 | 0.0146 |
| 4 | `regime__ret_skew_50` | 0.00339 | 0.0472 |
| 5 | `trend__adx_14` | 0.00319 | 0.0181 |
| 6 | `regime__choppiness_14` | 0.00307 | 0.0124 |
| 7 | `swing_position__dist_to_low_240` | 0.00215 | 0.0183 |
| 8 | `returns__autocorr_1_50` | 0.00183 | 0.0337 |
| 9 | `regime__trend_strength_100` | 0.00123 | 0.0351 |
| 10 | `trend__macd` | 0.00118 | 0.0260 |
| 11 | `trend__macd_hist` | 0.00115 | 0.0126 |
| 12 | `regime__ret_kurt_50` | 0.00059 | 0.0242 |
| 13 | `microstructure__cvd_change_50` | 0.00056 | 0.0160 |
| 14 | `time__is_us` | 0.00027 | 0.0161 |
| 15 | `ichimoku__tk_spread` | 0.00017 | 0.0184 |
| 16 | `volume__obv` | 0.00008 | 0.0757 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__4h_rsi_14` | 7.42 ⚠️ |
| `trend__macd` | 4.79 ✅ |
| `regime__trend_strength_100` | 4.78 ✅ |
| `ichimoku__tk_spread` | 2.20 ✅ |
| `multi_timeframe__4h_price_vs_ema200` | 2.09 ✅ |
| `microstructure__cvd_change_50` | 1.83 ✅ |
| `trend__macd_hist` | 1.41 ✅ |
| `swing_position__dist_to_low_240` | 1.33 ✅ |
| `regime__ret_skew_50` | 1.33 ✅ |
| `trend__adx_14` | 1.23 ✅ |
| `regime__ret_kurt_50` | 1.22 ✅ |
| `regime__choppiness_14` | 1.20 ✅ |
| `volume__obv` | 1.10 ✅ |
| `returns__autocorr_1_50` | 1.07 ✅ |
| `time__dom_sin` | 1.06 ✅ |
| `time__is_us` | 1.00 ✅ |

## Decision

**MODEL_LAB** — final=16, top_perm=0.01000, top_mi=0.4162, max_vif=7.42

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

![joint_multi_timeframe_4h_price_vs_ema200](plots/joint_multi_timeframe_4h_price_vs_ema200.png)

![joint_multi_timeframe_4h_rsi_14](plots/joint_multi_timeframe_4h_rsi_14.png)

![joint_time_dom_sin](plots/joint_time_dom_sin.png)
