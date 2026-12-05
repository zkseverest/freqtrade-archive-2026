# Feature Lab: mp_20260523_122830_DOT_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `DOT/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **220**
- After correlation prune: **177**
- After MI top-N: **60**
- After permutation importance: **22**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ichimoku__senkou_a_vs_b` | 0.03002 | 0.0225 |
| 2 | `returns__autocorr_1_50` | 0.02034 | 0.0613 |
| 3 | `sequence_patterns__dir_signature_8` | 0.01471 | 0.0258 |
| 4 | `returns__logret_lag_8` | 0.00843 | 0.0185 |
| 5 | `multi_timeframe__4h_rsi_14` | 0.00755 | 0.0297 |
| 6 | `microstructure__body_ratio` | 0.00737 | 0.0478 |
| 7 | `volatility__atr_ratio_200` | 0.00704 | 0.0371 |
| 8 | `microstructure__cvd_change_50` | 0.00695 | 0.0617 |
| 9 | `time__dom_sin` | 0.00636 | 0.1188 |
| 10 | `regime__hurst_50` | 0.00605 | 0.0279 |
| 11 | `ichimoku__price_to_cloud_bot` | 0.00585 | 0.0175 |
| 12 | `multi_timeframe__4h_atr_pct` | 0.00530 | 0.0599 |
| 13 | `trend__ema_dist_20` | 0.00507 | 0.0346 |
| 14 | `time__dom_cos` | 0.00432 | 0.0795 |
| 15 | `returns__cum_ret_50` | 0.00295 | 0.0649 |
| 16 | `sequence_patterns__lh_count_5` | 0.00154 | 0.0431 |
| 17 | `volatility__realized_vol_30` | 0.00151 | 0.0197 |
| 18 | `macd_extended__hist_acceleration` | 0.00115 | 0.0379 |
| 19 | `macd_extended__divergence_5` | 0.00076 | 0.0167 |
| 20 | `trend__dmn_28` | 0.00057 | 0.0217 |
| 21 | `sequence_patterns__range_expansion_5_20` | 0.00036 | 0.0301 |
| 22 | `sequence_patterns__is_wr4` | 0.00019 | 0.0326 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__4h_rsi_14` | 8.14 ⚠️ |
| `trend__dmn_28` | 7.53 ⚠️ |
| `returns__cum_ret_50` | 7.32 ⚠️ |
| `volatility__realized_vol_30` | 5.05 ⚠️ |
| `ichimoku__price_to_cloud_bot` | 4.82 ✅ |
| `multi_timeframe__4h_atr_pct` | 4.22 ✅ |
| `microstructure__cvd_change_50` | 3.95 ✅ |
| `trend__ema_dist_20` | 3.11 ✅ |
| `macd_extended__hist_acceleration` | 3.00 ✅ |
| `volatility__atr_ratio_200` | 2.95 ✅ |
| `returns__autocorr_1_50` | 1.71 ✅ |
| `sequence_patterns__range_expansion_5_20` | 1.69 ✅ |
| `microstructure__body_ratio` | 1.45 ✅ |
| `regime__hurst_50` | 1.43 ✅ |
| `sequence_patterns__lh_count_5` | 1.38 ✅ |
| `ichimoku__senkou_a_vs_b` | 1.37 ✅ |
| `sequence_patterns__is_wr4` | 1.28 ✅ |
| `sequence_patterns__dir_signature_8` | 1.23 ✅ |
| `returns__logret_lag_8` | 1.20 ✅ |
| `time__dom_cos` | 1.19 ✅ |
| `time__dom_sin` | 1.19 ✅ |
| `macd_extended__divergence_5` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=22, top_perm=0.03002, top_mi=0.1188, max_vif=8.14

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

![joint_ichimoku_senkou_a_vs_b](plots/joint_ichimoku_senkou_a_vs_b.png)

![joint_returns_autocorr_1_50](plots/joint_returns_autocorr_1_50.png)

![joint_sequence_patterns_dir_signature_8](plots/joint_sequence_patterns_dir_signature_8.png)
