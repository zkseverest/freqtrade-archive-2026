# Feature Lab: mp_20260523_122830_EGLD_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `EGLD/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **220**
- After correlation prune: **173**
- After MI top-N: **60**
- After permutation importance: **25**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume__vol_ratio_20` | 0.01947 | 0.0447 |
| 2 | `volatility__gk_vol_10` | 0.01801 | 0.0737 |
| 3 | `volume__vol_zscore_50` | 0.01050 | 0.0450 |
| 4 | `volatility__realized_vol_10` | 0.00989 | 0.0216 |
| 5 | `returns__zscore_20` | 0.00806 | 0.0399 |
| 6 | `swing_position__dist_to_low_240` | 0.00765 | 0.0185 |
| 7 | `swing_position__dist_to_low_8` | 0.00616 | 0.0151 |
| 8 | `swing_position__dist_to_high_8` | 0.00496 | 0.0205 |
| 9 | `microstructure__cvd_change_20` | 0.00485 | 0.0400 |
| 10 | `time__hour_cos` | 0.00483 | 0.0209 |
| 11 | `volume__obv_change_10` | 0.00453 | 0.0926 |
| 12 | `macd_extended__macd_zscore_50` | 0.00359 | 0.0262 |
| 13 | `ichimoku__price_to_cloud_bot` | 0.00352 | 0.0261 |
| 14 | `sequence_patterns__is_wr4` | 0.00327 | 0.0228 |
| 15 | `volatility__atr_ratio_200` | 0.00262 | 0.0269 |
| 16 | `swing_position__dist_to_high_48` | 0.00234 | 0.0168 |
| 17 | `volatility__realized_vol_30` | 0.00228 | 0.0334 |
| 18 | `regime__trend_strength_20` | 0.00199 | 0.0324 |
| 19 | `swing_position__dist_to_high_120` | 0.00151 | 0.0570 |
| 20 | `returns__autocorr_1_20` | 0.00139 | 0.0164 |
| 21 | `returns__cum_ret_50` | 0.00110 | 0.0582 |
| 22 | `multi_timeframe__4h_trend` | 0.00108 | 0.0521 |
| 23 | `sequence_patterns__trend_structure_10` | 0.00087 | 0.1025 |
| 24 | `sequence_patterns__hl_count_5` | 0.00077 | 0.0675 |
| 25 | `sequence_patterns__outside_bar_density_20` | 0.00070 | 0.0180 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `regime__trend_strength_20` | 7.11 ⚠️ |
| `volatility__realized_vol_10` | 7.06 ⚠️ |
| `ichimoku__price_to_cloud_bot` | 6.55 ⚠️ |
| `volume__vol_zscore_50` | 6.46 ⚠️ |
| `volume__vol_ratio_20` | 6.41 ⚠️ |
| `macd_extended__macd_zscore_50` | 6.13 ⚠️ |
| `volatility__atr_ratio_200` | 5.55 ⚠️ |
| `returns__cum_ret_50` | 5.37 ⚠️ |
| `multi_timeframe__4h_trend` | 4.95 ✅ |
| `returns__zscore_20` | 4.88 ✅ |
| `volatility__realized_vol_30` | 4.62 ✅ |
| `volatility__gk_vol_10` | 4.35 ✅ |
| `swing_position__dist_to_high_48` | 3.16 ✅ |
| `swing_position__dist_to_high_8` | 2.79 ✅ |
| `swing_position__dist_to_high_120` | 2.77 ✅ |
| `swing_position__dist_to_low_8` | 2.68 ✅ |
| `microstructure__cvd_change_20` | 2.65 ✅ |
| `sequence_patterns__trend_structure_10` | 2.60 ✅ |
| `sequence_patterns__hl_count_5` | 1.78 ✅ |
| `swing_position__dist_to_low_240` | 1.38 ✅ |
| `volume__obv_change_10` | 1.35 ✅ |
| `sequence_patterns__is_wr4` | 1.29 ✅ |
| `returns__autocorr_1_20` | 1.24 ✅ |
| `time__hour_cos` | 1.12 ✅ |
| `sequence_patterns__outside_bar_density_20` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=25, top_perm=0.01947, top_mi=0.1025, max_vif=7.11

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

![joint_volatility_gk_vol_10](plots/joint_volatility_gk_vol_10.png)

![joint_volume_vol_ratio_20](plots/joint_volume_vol_ratio_20.png)

![joint_volume_vol_zscore_50](plots/joint_volume_vol_zscore_50.png)
