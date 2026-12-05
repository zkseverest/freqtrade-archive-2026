# Feature Lab: mp_20260523_122830_ATOM_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ATOM/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **220**
- After correlation prune: **184**
- After MI top-N: **60**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volatility__realized_vol_10` | 0.05017 | 0.0831 |
| 2 | `time__dow_sin` | 0.03884 | 0.0309 |
| 3 | `returns__ret_lag_2` | 0.01748 | 0.0348 |
| 4 | `returns__autocorr_1_50` | 0.01316 | 0.0166 |
| 5 | `ichimoku__chikou_vs_cloud_bot_26` | 0.01250 | 0.0233 |
| 6 | `multi_timeframe__1d_ema_dist_20` | 0.01202 | 0.1150 |
| 7 | `sequence_patterns__is_wr7` | 0.01016 | 0.0537 |
| 8 | `momentum__cci_21` | 0.00936 | 0.0428 |
| 9 | `microstructure__cvd_change_20` | 0.00774 | 0.0452 |
| 10 | `returns__cum_ret_3` | 0.00762 | 0.0605 |
| 11 | `sequence_patterns__hh_count_20` | 0.00586 | 0.0391 |
| 12 | `swing_position__dist_to_high_120` | 0.00496 | 0.0239 |
| 13 | `volume__obv_change_10` | 0.00482 | 0.0234 |
| 14 | `ichimoku__tk_spread` | 0.00417 | 0.0310 |
| 15 | `volume__cmf_20` | 0.00292 | 0.0412 |
| 16 | `macd_extended__signal_zscore_50` | 0.00282 | 0.0769 |
| 17 | `swing_position__dist_to_high_24` | 0.00275 | 0.0377 |
| 18 | `time__dom_cos` | 0.00239 | 0.0561 |
| 19 | `swing_position__dist_to_low_8` | 0.00203 | 0.0268 |
| 20 | `macd_extended__hist_persistence` | 0.00193 | 0.0236 |
| 21 | `swing_position__dist_to_high_16` | 0.00185 | 0.0317 |
| 22 | `momentum__stoch_d_9` | 0.00158 | 0.0259 |
| 23 | `time__is_sunday` | 0.00099 | 0.0242 |
| 24 | `trend__macd_hist` | 0.00086 | 0.0712 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `swing_position__dist_to_high_24` | 8.69 ⚠️ |
| `swing_position__dist_to_high_16` | 8.68 ⚠️ |
| `ichimoku__tk_spread` | 5.91 ⚠️ |
| `momentum__stoch_d_9` | 5.82 ⚠️ |
| `returns__cum_ret_3` | 5.56 ⚠️ |
| `trend__macd_hist` | 5.29 ⚠️ |
| `macd_extended__signal_zscore_50` | 4.79 ✅ |
| `returns__ret_lag_2` | 3.78 ✅ |
| `swing_position__dist_to_low_8` | 3.19 ✅ |
| `ichimoku__chikou_vs_cloud_bot_26` | 2.81 ✅ |
| `sequence_patterns__hh_count_20` | 2.76 ✅ |
| `microstructure__cvd_change_20` | 2.54 ✅ |
| `volatility__realized_vol_10` | 2.53 ✅ |
| `volume__cmf_20` | 2.37 ✅ |
| `swing_position__dist_to_high_120` | 1.93 ✅ |
| `volume__obv_change_10` | 1.92 ✅ |
| `momentum__cci_21` | 1.91 ✅ |
| `multi_timeframe__1d_ema_dist_20` | 1.61 ✅ |
| `time__dow_sin` | 1.44 ✅ |
| `time__is_sunday` | 1.44 ✅ |
| `returns__autocorr_1_50` | 1.34 ✅ |
| `sequence_patterns__is_wr7` | 1.33 ✅ |
| `time__dom_cos` | 1.17 ✅ |
| `macd_extended__hist_persistence` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.05017, top_mi=0.1150, max_vif=8.69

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

![joint_returns_ret_lag_2](plots/joint_returns_ret_lag_2.png)

![joint_time_dow_sin](plots/joint_time_dow_sin.png)

![joint_volatility_realized_vol_10](plots/joint_volatility_realized_vol_10.png)
