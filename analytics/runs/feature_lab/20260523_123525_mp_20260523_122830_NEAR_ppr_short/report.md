# Feature Lab: mp_20260523_122830_NEAR_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `NEAR/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **220**
- After correlation prune: **178**
- After MI top-N: **60**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `swing_position__swing_pos_48` | 0.02103 | 0.0409 |
| 2 | `ichimoku__chikou_vs_cloud_top_26` | 0.02047 | 0.0773 |
| 3 | `returns__zscore_20` | 0.02043 | 0.0339 |
| 4 | `macd_extended__price_macd_corr_20` | 0.01707 | 0.0517 |
| 5 | `volume__mfi_28` | 0.01370 | 0.0309 |
| 6 | `ichimoku__cloud_thickness` | 0.01304 | 0.0351 |
| 7 | `microstructure__body_ratio` | 0.01114 | 0.0545 |
| 8 | `time__dom_sin` | 0.00963 | 0.0977 |
| 9 | `swing_position__swing_pos_240` | 0.00522 | 0.0556 |
| 10 | `momentum__stoch_d_9` | 0.00487 | 0.0566 |
| 11 | `momentum__cci_14` | 0.00467 | 0.0356 |
| 12 | `sequence_patterns__inside_bar_density_20` | 0.00451 | 0.0863 |
| 13 | `multi_timeframe__1d_atr_pct` | 0.00377 | 0.0631 |
| 14 | `momentum__cci_21` | 0.00372 | 0.0520 |
| 15 | `regime__is_trending` | 0.00336 | 0.1873 |
| 16 | `volatility__bb_width_20` | 0.00329 | 0.0280 |
| 17 | `swing_position__dist_to_high_240` | 0.00299 | 0.0390 |
| 18 | `time__hours_to_friday_8utc` | 0.00274 | 0.0516 |
| 19 | `momentum__cci_28` | 0.00261 | 0.0404 |
| 20 | `volume__vol_ratio_20` | 0.00236 | 0.0853 |
| 21 | `volume__eom_14` | 0.00216 | 0.0402 |
| 22 | `volatility__realized_vol_30` | 0.00145 | 0.0362 |
| 23 | `multi_timeframe__4h_atr_pct` | 0.00140 | 0.0171 |
| 24 | `volume__obv` | 0.00127 | 0.0237 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `momentum__cci_21` | 6.45 ⚠️ |
| `returns__zscore_20` | 6.34 ⚠️ |
| `multi_timeframe__4h_atr_pct` | 6.09 ⚠️ |
| `swing_position__swing_pos_48` | 5.28 ⚠️ |
| `volatility__realized_vol_30` | 5.16 ⚠️ |
| `momentum__stoch_d_9` | 4.34 ✅ |
| `momentum__cci_28` | 4.06 ✅ |
| `volatility__bb_width_20` | 3.76 ✅ |
| `swing_position__swing_pos_240` | 3.50 ✅ |
| `swing_position__dist_to_high_240` | 3.45 ✅ |
| `momentum__cci_14` | 3.28 ✅ |
| `ichimoku__chikou_vs_cloud_top_26` | 3.10 ✅ |
| `multi_timeframe__1d_atr_pct` | 2.81 ✅ |
| `volume__mfi_28` | 2.65 ✅ |
| `macd_extended__price_macd_corr_20` | 1.98 ✅ |
| `regime__is_trending` | 1.64 ✅ |
| `volume__eom_14` | 1.48 ✅ |
| `volume__vol_ratio_20` | 1.33 ✅ |
| `ichimoku__cloud_thickness` | 1.25 ✅ |
| `volume__obv` | 1.16 ✅ |
| `time__hours_to_friday_8utc` | 1.13 ✅ |
| `time__dom_sin` | 1.12 ✅ |
| `microstructure__body_ratio` | 1.11 ✅ |
| `sequence_patterns__inside_bar_density_20` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.02103, top_mi=0.1873, max_vif=6.45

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

![joint_ichimoku_chikou_vs_cloud_top_26](plots/joint_ichimoku_chikou_vs_cloud_top_26.png)

![joint_returns_zscore_20](plots/joint_returns_zscore_20.png)

![joint_swing_position_swing_pos_48](plots/joint_swing_position_swing_pos_48.png)
