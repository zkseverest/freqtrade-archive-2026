# Feature Lab: mp_20260523_122830_ENJ_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ENJ/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **217**
- After correlation prune: **170**
- After MI top-N: **60**
- After permutation importance: **22**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ichimoku__cloud_thickness` | 0.02343 | 0.0327 |
| 2 | `returns__logret_lag_8` | 0.01983 | 0.0307 |
| 3 | `swing_position__swing_pos_240` | 0.01396 | 0.0291 |
| 4 | `time__hours_to_friday_8utc` | 0.01272 | 0.0637 |
| 5 | `swing_position__dist_to_low_240` | 0.01129 | 0.0954 |
| 6 | `returns__cum_ret_3` | 0.01002 | 0.0275 |
| 7 | `momentum__cci_14` | 0.00987 | 0.0355 |
| 8 | `volatility__realized_vol_60` | 0.00909 | 0.0460 |
| 9 | `swing_position__dist_to_high_120` | 0.00893 | 0.0343 |
| 10 | `volatility__atr_ratio_100` | 0.00743 | 0.0419 |
| 11 | `multi_timeframe__1d_ema_dist_20` | 0.00717 | 0.0657 |
| 12 | `sequence_patterns__dir_signature_4` | 0.00513 | 0.0776 |
| 13 | `macd_extended__price_macd_corr_10` | 0.00426 | 0.0541 |
| 14 | `volatility__gk_vol_30` | 0.00317 | 0.0318 |
| 15 | `sequence_patterns__trend_structure_20` | 0.00317 | 0.1059 |
| 16 | `sequence_patterns__inside_bar_density_20` | 0.00312 | 0.0768 |
| 17 | `multi_timeframe__1d_trend` | 0.00219 | 0.0729 |
| 18 | `returns__autocorr_1_50` | 0.00197 | 0.0481 |
| 19 | `returns__cum_ret_50` | 0.00169 | 0.0308 |
| 20 | `time__month_cos` | 0.00162 | 0.0316 |
| 21 | `sequence_patterns__is_wr4` | 0.00151 | 0.0234 |
| 22 | `time__dom_cos` | 0.00145 | 0.0449 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `swing_position__swing_pos_240` | 7.23 ⚠️ |
| `multi_timeframe__1d_ema_dist_20` | 6.13 ⚠️ |
| `multi_timeframe__1d_trend` | 4.17 ✅ |
| `swing_position__dist_to_low_240` | 3.50 ✅ |
| `volatility__gk_vol_30` | 3.42 ✅ |
| `swing_position__dist_to_high_120` | 3.18 ✅ |
| `volatility__atr_ratio_100` | 3.03 ✅ |
| `returns__cum_ret_50` | 2.80 ✅ |
| `volatility__realized_vol_60` | 2.57 ✅ |
| `sequence_patterns__trend_structure_20` | 1.83 ✅ |
| `time__month_cos` | 1.82 ✅ |
| `momentum__cci_14` | 1.77 ✅ |
| `ichimoku__cloud_thickness` | 1.42 ✅ |
| `returns__cum_ret_3` | 1.31 ✅ |
| `time__dom_cos` | 1.30 ✅ |
| `macd_extended__price_macd_corr_10` | 1.26 ✅ |
| `sequence_patterns__dir_signature_4` | 1.25 ✅ |
| `sequence_patterns__is_wr4` | 1.22 ✅ |
| `sequence_patterns__inside_bar_density_20` | 1.20 ✅ |
| `returns__logret_lag_8` | 1.19 ✅ |
| `returns__autocorr_1_50` | 1.13 ✅ |
| `time__hours_to_friday_8utc` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=22, top_perm=0.02343, top_mi=0.1059, max_vif=7.23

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

![joint_ichimoku_cloud_thickness](plots/joint_ichimoku_cloud_thickness.png)

![joint_returns_logret_lag_8](plots/joint_returns_logret_lag_8.png)

![joint_swing_position_swing_pos_240](plots/joint_swing_position_swing_pos_240.png)
