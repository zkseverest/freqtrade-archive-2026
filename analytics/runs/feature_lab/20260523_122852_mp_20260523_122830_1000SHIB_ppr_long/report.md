# Feature Lab: mp_20260523_122830_1000SHIB_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `1000SHIB/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **214**
- After correlation prune: **165**
- After MI top-N: **60**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `sequence_patterns__inside_bar_density_20` | 0.02888 | 0.0217 |
| 2 | `volume__cmf_20` | 0.01988 | 0.0170 |
| 3 | `ichimoku__chikou_dist` | 0.01249 | 0.0187 |
| 4 | `momentum__stoch_d_14` | 0.01072 | 0.0641 |
| 5 | `macd_extended__bars_since_macd_zero_cross` | 0.01038 | 0.0157 |
| 6 | `regime__trend_strength_50` | 0.01029 | 0.0620 |
| 7 | `time__hours_to_friday_8utc` | 0.00932 | 0.0510 |
| 8 | `time__dow_sin` | 0.00892 | 0.0245 |
| 9 | `ichimoku__price_to_cloud_bot` | 0.00820 | 0.0232 |
| 10 | `trend__dmn_28` | 0.00741 | 0.0530 |
| 11 | `volatility__atr_28` | 0.00546 | 0.0655 |
| 12 | `macd_extended__divergence_5` | 0.00431 | 0.0413 |
| 13 | `macd_extended__bars_since_hist_flip` | 0.00430 | 0.0238 |
| 14 | `volume__cmf_50` | 0.00407 | 0.0844 |
| 15 | `sequence_patterns__same_dir_count_5` | 0.00405 | 0.0185 |
| 16 | `returns__ret_lag_5` | 0.00387 | 0.0306 |
| 17 | `volume__obv` | 0.00369 | 0.0320 |
| 18 | `momentum__cci_21` | 0.00345 | 0.0390 |
| 19 | `sequence_patterns__close_pos_in_5_range` | 0.00294 | 0.0310 |
| 20 | `returns__autocorr_1_50` | 0.00291 | 0.0284 |
| 21 | `sequence_patterns__dir_signature_4` | 0.00225 | 0.0252 |
| 22 | `multi_timeframe__1d_atr_pct` | 0.00200 | 0.0324 |
| 23 | `volatility__atr_7` | 0.00187 | 0.0219 |
| 24 | `sequence_patterns__ll_count_10` | 0.00175 | 0.0527 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ichimoku__price_to_cloud_bot` | 9.79 ⚠️ |
| `ichimoku__chikou_dist` | 6.19 ⚠️ |
| `volatility__atr_28` | 6.12 ⚠️ |
| `regime__trend_strength_50` | 5.99 ⚠️ |
| `trend__dmn_28` | 5.41 ⚠️ |
| `momentum__stoch_d_14` | 3.89 ✅ |
| `sequence_patterns__same_dir_count_5` | 3.11 ✅ |
| `sequence_patterns__dir_signature_4` | 2.85 ✅ |
| `volume__cmf_50` | 2.55 ✅ |
| `time__dow_sin` | 2.47 ✅ |
| `sequence_patterns__ll_count_10` | 2.45 ✅ |
| `volume__cmf_20` | 2.44 ✅ |
| `time__hours_to_friday_8utc` | 2.41 ✅ |
| `multi_timeframe__1d_atr_pct` | 1.85 ✅ |
| `sequence_patterns__close_pos_in_5_range` | 1.75 ✅ |
| `volatility__atr_7` | 1.70 ✅ |
| `momentum__cci_21` | 1.60 ✅ |
| `volume__obv` | 1.45 ✅ |
| `returns__ret_lag_5` | 1.32 ✅ |
| `macd_extended__bars_since_macd_zero_cross` | 1.31 ✅ |
| `returns__autocorr_1_50` | 1.24 ✅ |
| `sequence_patterns__inside_bar_density_20` | 1.21 ✅ |
| `macd_extended__divergence_5` | 1.20 ✅ |
| `macd_extended__bars_since_hist_flip` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.02888, top_mi=0.0844, max_vif=9.79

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

![joint_ichimoku_chikou_dist](plots/joint_ichimoku_chikou_dist.png)

![joint_sequence_patterns_inside_bar_density_20](plots/joint_sequence_patterns_inside_bar_density_20.png)

![joint_volume_cmf_20](plots/joint_volume_cmf_20.png)
