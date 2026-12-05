# Feature Lab: mp_20260523_122830_LTC_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `LTC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **175**
- After MI top-N: **60**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `returns__autocorr_1_50` | 0.03731 | 0.0327 |
| 2 | `regime__ret_skew_50` | 0.02977 | 0.0559 |
| 3 | `volatility__atr_ratio_200` | 0.01793 | 0.0808 |
| 4 | `ichimoku__price_to_cloud_bot` | 0.01683 | 0.0388 |
| 5 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.01354 | 0.0324 |
| 6 | `microstructure__cvd_change_20` | 0.00924 | 0.0621 |
| 7 | `swing_position__dist_to_low_48` | 0.00876 | 0.0238 |
| 8 | `macd_extended__hist_energy_20` | 0.00858 | 0.0864 |
| 9 | `returns__cum_ret_3` | 0.00783 | 0.0363 |
| 10 | `time__dom_cos` | 0.00713 | 0.0428 |
| 11 | `time__hour_cos` | 0.00529 | 0.0324 |
| 12 | `multi_timeframe__1d_ema_dist_20` | 0.00448 | 0.0393 |
| 13 | `ichimoku__price_to_cloud_top` | 0.00441 | 0.0249 |
| 14 | `volatility__realized_vol_60` | 0.00180 | 0.0380 |
| 15 | `swing_position__swing_pos_48` | 0.00130 | 0.0252 |
| 16 | `macd_extended__divergence_5` | 0.00110 | 0.0235 |
| 17 | `ichimoku__chikou_above_price` | 0.00105 | 0.0656 |
| 18 | `sequence_patterns__outside_bar_density_10` | 0.00103 | 0.0358 |
| 19 | `regime__choppiness_28` | 0.00051 | 0.0219 |
| 20 | `time__is_monday` | 0.00035 | 0.0384 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ichimoku__price_to_cloud_bot` | 9.57 ⚠️ |
| `ichimoku__price_to_cloud_top` | 7.73 ⚠️ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 7.12 ⚠️ |
| `swing_position__swing_pos_48` | 5.99 ⚠️ |
| `volatility__atr_ratio_200` | 5.87 ⚠️ |
| `swing_position__dist_to_low_48` | 4.03 ✅ |
| `macd_extended__hist_energy_20` | 3.11 ✅ |
| `volatility__realized_vol_60` | 2.75 ✅ |
| `multi_timeframe__1d_ema_dist_20` | 2.07 ✅ |
| `ichimoku__chikou_above_price` | 2.04 ✅ |
| `regime__choppiness_28` | 1.77 ✅ |
| `microstructure__cvd_change_20` | 1.66 ✅ |
| `regime__ret_skew_50` | 1.44 ✅ |
| `returns__cum_ret_3` | 1.33 ✅ |
| `returns__autocorr_1_50` | 1.25 ✅ |
| `macd_extended__divergence_5` | 1.18 ✅ |
| `time__is_monday` | 1.14 ✅ |
| `time__hour_cos` | 1.10 ✅ |
| `sequence_patterns__outside_bar_density_10` | 1.10 ✅ |
| `time__dom_cos` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.03731, top_mi=0.0864, max_vif=9.57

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

![joint_regime_ret_skew_50](plots/joint_regime_ret_skew_50.png)

![joint_returns_autocorr_1_50](plots/joint_returns_autocorr_1_50.png)

![joint_volatility_atr_ratio_200](plots/joint_volatility_atr_ratio_200.png)
