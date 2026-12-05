# Feature Lab: mp_20260523_122830_XMR_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `XMR/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **221**
- After correlation prune: **173**
- After MI top-N: **60**
- After permutation importance: **25**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volatility__atr_ratio_200` | 0.02777 | 0.0928 |
| 2 | `swing_position__swing_pos_240` | 0.01130 | 0.0919 |
| 3 | `macd_extended__hist_persistence` | 0.00762 | 0.0198 |
| 4 | `macd_extended__price_macd_corr_20` | 0.00709 | 0.0485 |
| 5 | `volume__obv_change_10` | 0.00616 | 0.0319 |
| 6 | `microstructure__cvd_change_20` | 0.00606 | 0.0241 |
| 7 | `volume__cmf_20` | 0.00519 | 0.0506 |
| 8 | `momentum__roc_10` | 0.00505 | 0.0253 |
| 9 | `volume__cmf_50` | 0.00494 | 0.1043 |
| 10 | `volume__obv` | 0.00460 | 0.0479 |
| 11 | `momentum__cci_21` | 0.00415 | 0.0296 |
| 12 | `macd_extended__price_macd_corr_10` | 0.00364 | 0.0281 |
| 13 | `trend__adx_28` | 0.00330 | 0.0195 |
| 14 | `macd_extended__divergence_5` | 0.00282 | 0.0243 |
| 15 | `sequence_patterns__dir_signature_8` | 0.00278 | 0.0194 |
| 16 | `time__is_europe` | 0.00254 | 0.0300 |
| 17 | `volatility__atr_7` | 0.00237 | 0.1034 |
| 18 | `macd_extended__divergence_10` | 0.00219 | 0.0164 |
| 19 | `momentum__stoch_d_14` | 0.00166 | 0.0449 |
| 20 | `microstructure__gap_open` | 0.00074 | 0.0503 |
| 21 | `sequence_patterns__is_wr7` | 0.00052 | 0.0424 |
| 22 | `ichimoku__chikou_vs_cloud_bot_26` | 0.00049 | 0.0379 |
| 23 | `volatility__bb_width_50` | 0.00046 | 0.0295 |
| 24 | `time__is_us` | 0.00041 | 0.0146 |
| 25 | `volatility__realized_vol_30` | 0.00012 | 0.0370 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility__atr_7` | 9.84 ⚠️ |
| `volatility__realized_vol_30` | 9.27 ⚠️ |
| `volatility__atr_ratio_200` | 6.55 ⚠️ |
| `volatility__bb_width_50` | 6.17 ⚠️ |
| `momentum__roc_10` | 3.05 ✅ |
| `ichimoku__chikou_vs_cloud_bot_26` | 2.98 ✅ |
| `swing_position__swing_pos_240` | 2.67 ✅ |
| `momentum__stoch_d_14` | 2.53 ✅ |
| `momentum__cci_21` | 2.44 ✅ |
| `volume__cmf_20` | 2.42 ✅ |
| `trend__adx_28` | 2.30 ✅ |
| `volume__cmf_50` | 2.22 ✅ |
| `microstructure__cvd_change_20` | 1.98 ✅ |
| `macd_extended__price_macd_corr_20` | 1.73 ✅ |
| `macd_extended__price_macd_corr_10` | 1.48 ✅ |
| `macd_extended__divergence_10` | 1.45 ✅ |
| `sequence_patterns__dir_signature_8` | 1.20 ✅ |
| `volume__obv` | 1.18 ✅ |
| `macd_extended__divergence_5` | 1.17 ✅ |
| `sequence_patterns__is_wr7` | 1.17 ✅ |
| `time__is_europe` | 1.13 ✅ |
| `macd_extended__hist_persistence` | 1.12 ✅ |
| `microstructure__gap_open` | 1.11 ✅ |
| `time__is_us` | 1.10 ✅ |
| `volume__obv_change_10` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=25, top_perm=0.02777, top_mi=0.1043, max_vif=9.84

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

![joint_macd_extended_hist_persistence](plots/joint_macd_extended_hist_persistence.png)

![joint_swing_position_swing_pos_240](plots/joint_swing_position_swing_pos_240.png)

![joint_volatility_atr_ratio_200](plots/joint_volatility_atr_ratio_200.png)
