# Feature Lab: mp_20260523_122830_LTC_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `LTC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **169**
- After MI top-N: **60**
- After permutation importance: **22**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `returns__autocorr_1_50` | 0.02555 | 0.0385 |
| 2 | `multi_timeframe__4h_adx` | 0.02332 | 0.1066 |
| 3 | `returns__ret_lag_13` | 0.01416 | 0.0176 |
| 4 | `regime__hurst_50` | 0.01032 | 0.0808 |
| 5 | `macd_extended__divergence_5` | 0.00921 | 0.0291 |
| 6 | `swing_position__dist_to_high_8` | 0.00892 | 0.0468 |
| 7 | `volume__obv` | 0.00856 | 0.0199 |
| 8 | `momentum__cci_14` | 0.00783 | 0.0365 |
| 9 | `macd_extended__bars_since_hist_flip` | 0.00641 | 0.0259 |
| 10 | `volatility__atr_ratio_200` | 0.00635 | 0.0200 |
| 11 | `momentum__roc_10` | 0.00601 | 0.0431 |
| 12 | `volume__eom_14` | 0.00592 | 0.0181 |
| 13 | `regime__vol_regime` | 0.00502 | 0.0177 |
| 14 | `momentum__willr_28` | 0.00490 | 0.0199 |
| 15 | `volume__cmf_20` | 0.00427 | 0.0649 |
| 16 | `sequence_patterns__outside_bar_density_20` | 0.00381 | 0.0589 |
| 17 | `multi_timeframe__1d_trend` | 0.00198 | 0.0269 |
| 18 | `trend__ema_dist_50` | 0.00053 | 0.0515 |
| 19 | `sequence_patterns__ll_count_10` | 0.00035 | 0.0587 |
| 20 | `microstructure__true_range_rel` | 0.00031 | 0.0416 |
| 21 | `regime__is_trending` | 0.00008 | 0.0191 |
| 22 | `sequence_patterns__is_wr7` | 0.00003 | 0.0226 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `momentum__roc_10` | 5.13 ⚠️ |
| `volume__eom_14` | 4.06 ✅ |
| `volatility__atr_ratio_200` | 3.59 ✅ |
| `trend__ema_dist_50` | 3.54 ✅ |
| `momentum__willr_28` | 3.33 ✅ |
| `microstructure__true_range_rel` | 2.75 ✅ |
| `swing_position__dist_to_high_8` | 2.20 ✅ |
| `sequence_patterns__ll_count_10` | 2.19 ✅ |
| `regime__vol_regime` | 2.07 ✅ |
| `multi_timeframe__1d_trend` | 1.94 ✅ |
| `volume__cmf_20` | 1.79 ✅ |
| `sequence_patterns__is_wr7` | 1.62 ✅ |
| `volume__obv` | 1.62 ✅ |
| `returns__ret_lag_13` | 1.56 ✅ |
| `momentum__cci_14` | 1.54 ✅ |
| `multi_timeframe__4h_adx` | 1.50 ✅ |
| `regime__hurst_50` | 1.47 ✅ |
| `returns__autocorr_1_50` | 1.41 ✅ |
| `regime__is_trending` | 1.34 ✅ |
| `sequence_patterns__outside_bar_density_20` | 1.21 ✅ |
| `macd_extended__divergence_5` | 1.15 ✅ |
| `macd_extended__bars_since_hist_flip` | 1.15 ✅ |

## Decision

**MODEL_LAB** — final=22, top_perm=0.02555, top_mi=0.1066, max_vif=5.13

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

![joint_returns_autocorr_1_50](plots/joint_returns_autocorr_1_50.png)

![joint_returns_ret_lag_13](plots/joint_returns_ret_lag_13.png)
