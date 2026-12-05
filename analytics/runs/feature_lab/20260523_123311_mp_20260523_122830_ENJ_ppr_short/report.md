# Feature Lab: mp_20260523_122830_ENJ_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ENJ/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **218**
- After correlation prune: **175**
- After MI top-N: **60**
- After permutation importance: **22**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volatility__bb_width_50` | 0.03427 | 0.0218 |
| 2 | `momentum__cci_21` | 0.03214 | 0.0228 |
| 3 | `trend__dmp_28` | 0.01628 | 0.0184 |
| 4 | `microstructure__body_ratio` | 0.01510 | 0.0336 |
| 5 | `returns__autocorr_1_20` | 0.01267 | 0.0307 |
| 6 | `ichimoku__cloud_thickness` | 0.01024 | 0.0237 |
| 7 | `returns__cum_ret_5` | 0.00782 | 0.0211 |
| 8 | `swing_position__dist_to_low_24` | 0.00775 | 0.0178 |
| 9 | `macd_extended__bars_since_macd_zero_cross` | 0.00694 | 0.0251 |
| 10 | `trend__ema_dist_10` | 0.00577 | 0.0345 |
| 11 | `momentum__cci_14` | 0.00574 | 0.0367 |
| 12 | `trend__ema_spread_20_50` | 0.00501 | 0.0398 |
| 13 | `ichimoku__price_vs_tenkan` | 0.00450 | 0.0257 |
| 14 | `sequence_patterns__is_wr7` | 0.00304 | 0.0413 |
| 15 | `multi_timeframe__4h_price_vs_ema200` | 0.00212 | 0.0670 |
| 16 | `sequence_patterns__is_nr4` | 0.00172 | 0.0693 |
| 17 | `regime__trend_strength_100` | 0.00137 | 0.0217 |
| 18 | `multi_timeframe__4h_ema_cross` | 0.00116 | 0.0346 |
| 19 | `sequence_patterns__ll_count_10` | 0.00090 | 0.0202 |
| 20 | `volume__obv_change_10` | 0.00086 | 0.0446 |
| 21 | `multi_timeframe__4h_atr_pct` | 0.00081 | 0.0236 |
| 22 | `macd_extended__price_macd_corr_10` | 0.00076 | 0.0635 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `trend__ema_dist_10` | 5.99 ⚠️ |
| `regime__trend_strength_100` | 4.27 ✅ |
| `trend__ema_spread_20_50` | 3.55 ✅ |
| `returns__cum_ret_5` | 3.33 ✅ |
| `momentum__cci_21` | 3.26 ✅ |
| `ichimoku__price_vs_tenkan` | 3.19 ✅ |
| `momentum__cci_14` | 3.13 ✅ |
| `swing_position__dist_to_low_24` | 2.91 ✅ |
| `volatility__bb_width_50` | 2.60 ✅ |
| `trend__dmp_28` | 2.27 ✅ |
| `multi_timeframe__4h_price_vs_ema200` | 2.22 ✅ |
| `multi_timeframe__4h_ema_cross` | 2.11 ✅ |
| `multi_timeframe__4h_atr_pct` | 2.01 ✅ |
| `sequence_patterns__ll_count_10` | 1.87 ✅ |
| `macd_extended__bars_since_macd_zero_cross` | 1.84 ✅ |
| `ichimoku__cloud_thickness` | 1.43 ✅ |
| `macd_extended__price_macd_corr_10` | 1.41 ✅ |
| `sequence_patterns__is_wr7` | 1.31 ✅ |
| `returns__autocorr_1_20` | 1.29 ✅ |
| `volume__obv_change_10` | 1.20 ✅ |
| `microstructure__body_ratio` | 1.14 ✅ |
| `sequence_patterns__is_nr4` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=22, top_perm=0.03427, top_mi=0.0693, max_vif=5.99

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

![joint_momentum_cci_21](plots/joint_momentum_cci_21.png)

![joint_trend_dmp_28](plots/joint_trend_dmp_28.png)

![joint_volatility_bb_width_50](plots/joint_volatility_bb_width_50.png)
