# Feature Lab: mp_20260523_122830_BTC_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `BTC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **172**
- After MI top-N: **60**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `swing_position__dist_to_low_120` | 0.02941 | 0.0476 |
| 2 | `regime__ret_kurt_50` | 0.01914 | 0.0714 |
| 3 | `sequence_patterns__inside_bar_density_20` | 0.01497 | 0.0343 |
| 4 | `swing_position__dist_to_high_16` | 0.01225 | 0.0587 |
| 5 | `returns__ret_lag_5` | 0.01162 | 0.0274 |
| 6 | `volatility__realized_vol_30` | 0.00573 | 0.0171 |
| 7 | `volume__mfi_14` | 0.00547 | 0.0351 |
| 8 | `multi_timeframe__4h_rsi_14` | 0.00457 | 0.0470 |
| 9 | `microstructure__cvd_change_50` | 0.00435 | 0.0299 |
| 10 | `microstructure__cvd_change_20` | 0.00346 | 0.0202 |
| 11 | `time__dom_sin` | 0.00283 | 0.0189 |
| 12 | `swing_position__dist_to_high_240` | 0.00246 | 0.0394 |
| 13 | `trend__ema_dist_10` | 0.00238 | 0.0395 |
| 14 | `momentum__stoch_d_14` | 0.00233 | 0.0267 |
| 15 | `regime__choppiness_28` | 0.00227 | 0.0565 |
| 16 | `time__dom_cos` | 0.00206 | 0.0260 |
| 17 | `time__dow_sin` | 0.00179 | 0.0550 |
| 18 | `ichimoku__chikou_vs_cloud_bot_26` | 0.00168 | 0.0318 |
| 19 | `sequence_patterns__is_wr4` | 0.00092 | 0.0435 |
| 20 | `sequence_patterns__outside_bar_density_10` | 0.00073 | 0.0427 |
| 21 | `regime__is_strong_trend` | 0.00055 | 0.0699 |
| 22 | `microstructure__gap_filled` | 0.00026 | 0.0474 |
| 23 | `sequence_patterns__dir_signature_4` | 0.00010 | 0.0540 |
| 24 | `sequence_patterns__hh_count_10` | 0.00008 | 0.0278 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__4h_rsi_14` | 8.50 ⚠️ |
| `ichimoku__chikou_vs_cloud_bot_26` | 6.42 ⚠️ |
| `momentum__stoch_d_14` | 5.35 ⚠️ |
| `swing_position__dist_to_high_16` | 5.09 ⚠️ |
| `volume__mfi_14` | 3.85 ✅ |
| `swing_position__dist_to_low_120` | 3.48 ✅ |
| `microstructure__cvd_change_20` | 3.15 ✅ |
| `microstructure__cvd_change_50` | 3.06 ✅ |
| `trend__ema_dist_10` | 2.92 ✅ |
| `swing_position__dist_to_high_240` | 2.53 ✅ |
| `sequence_patterns__hh_count_10` | 2.13 ✅ |
| `volatility__realized_vol_30` | 1.80 ✅ |
| `regime__choppiness_28` | 1.65 ✅ |
| `time__dow_sin` | 1.45 ✅ |
| `regime__ret_kurt_50` | 1.31 ✅ |
| `sequence_patterns__outside_bar_density_10` | 1.27 ✅ |
| `sequence_patterns__is_wr4` | 1.26 ✅ |
| `returns__ret_lag_5` | 1.25 ✅ |
| `regime__is_strong_trend` | 1.25 ✅ |
| `sequence_patterns__inside_bar_density_20` | 1.22 ✅ |
| `sequence_patterns__dir_signature_4` | 1.19 ✅ |
| `time__dom_sin` | 1.11 ✅ |
| `time__dom_cos` | 1.09 ✅ |
| `microstructure__gap_filled` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.02941, top_mi=0.0714, max_vif=8.50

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

![joint_regime_ret_kurt_50](plots/joint_regime_ret_kurt_50.png)

![joint_sequence_patterns_inside_bar_density_20](plots/joint_sequence_patterns_inside_bar_density_20.png)

![joint_swing_position_dist_to_low_120](plots/joint_swing_position_dist_to_low_120.png)
