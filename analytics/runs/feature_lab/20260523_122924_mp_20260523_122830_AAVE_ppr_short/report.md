# Feature Lab: mp_20260523_122830_AAVE_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `AAVE/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **174**
- After MI top-N: **60**
- After permutation importance: **21**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `returns__cum_ret_50` | 0.02397 | 0.0338 |
| 2 | `regime__ret_kurt_50` | 0.02287 | 0.0279 |
| 3 | `regime__choppiness_14` | 0.02010 | 0.0189 |
| 4 | `regime__ret_skew_50` | 0.01798 | 0.0282 |
| 5 | `swing_position__dist_to_high_48` | 0.01392 | 0.0361 |
| 6 | `microstructure__cvd_change_50` | 0.01301 | 0.0419 |
| 7 | `regime__trend_strength_100` | 0.01167 | 0.0410 |
| 8 | `volatility__atr_ratio_200` | 0.01143 | 0.0175 |
| 9 | `volume__mfi_28` | 0.00472 | 0.0662 |
| 10 | `macd_extended__macd_zscore_50` | 0.00434 | 0.0513 |
| 11 | `time__hour_sin` | 0.00432 | 0.0241 |
| 12 | `returns__logret_lag_5` | 0.00400 | 0.0639 |
| 13 | `swing_position__swing_pos_240` | 0.00268 | 0.0271 |
| 14 | `microstructure__true_range_rel` | 0.00251 | 0.0242 |
| 15 | `swing_position__dist_to_high_12` | 0.00236 | 0.0332 |
| 16 | `volume__obv` | 0.00224 | 0.0524 |
| 17 | `sequence_patterns__ll_count_10` | 0.00216 | 0.0257 |
| 18 | `time__month_cos` | 0.00142 | 0.0225 |
| 19 | `sequence_patterns__range_expansion_10_50` | 0.00106 | 0.0431 |
| 20 | `multi_timeframe__4h_ema_cross` | 0.00068 | 0.0339 |
| 21 | `swing_position__dist_to_high_240` | 0.00021 | 0.0417 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns__cum_ret_50` | 7.39 ⚠️ |
| `swing_position__swing_pos_240` | 5.24 ⚠️ |
| `regime__trend_strength_100` | 4.44 ✅ |
| `microstructure__cvd_change_50` | 4.07 ✅ |
| `swing_position__dist_to_high_240` | 3.73 ✅ |
| `macd_extended__macd_zscore_50` | 3.61 ✅ |
| `multi_timeframe__4h_ema_cross` | 3.47 ✅ |
| `swing_position__dist_to_high_48` | 3.16 ✅ |
| `swing_position__dist_to_high_12` | 3.06 ✅ |
| `volume__mfi_28` | 2.36 ✅ |
| `volatility__atr_ratio_200` | 1.99 ✅ |
| `time__month_cos` | 1.96 ✅ |
| `volume__obv` | 1.91 ✅ |
| `sequence_patterns__range_expansion_10_50` | 1.88 ✅ |
| `sequence_patterns__ll_count_10` | 1.78 ✅ |
| `microstructure__true_range_rel` | 1.69 ✅ |
| `regime__choppiness_14` | 1.66 ✅ |
| `regime__ret_skew_50` | 1.36 ✅ |
| `regime__ret_kurt_50` | 1.26 ✅ |
| `returns__logret_lag_5` | 1.21 ✅ |
| `time__hour_sin` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=21, top_perm=0.02397, top_mi=0.0662, max_vif=7.39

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

![joint_returns_cum_ret_50](plots/joint_returns_cum_ret_50.png)
