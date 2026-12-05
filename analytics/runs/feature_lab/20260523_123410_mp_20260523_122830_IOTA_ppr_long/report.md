# Feature Lab: mp_20260523_122830_IOTA_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `IOTA/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **183**
- After MI top-N: **60**
- After permutation importance: **25**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume__mfi_14` | 0.02174 | 0.0472 |
| 2 | `regime__choppiness_14` | 0.02004 | 0.1002 |
| 3 | `trend__dmn_28` | 0.01518 | 0.0440 |
| 4 | `sequence_patterns__range_expansion_5_20` | 0.01410 | 0.0516 |
| 5 | `volatility__bb_width_50` | 0.01391 | 0.0547 |
| 6 | `returns__cum_ret_50` | 0.01123 | 0.0343 |
| 7 | `returns__ret_lag_8` | 0.00663 | 0.0327 |
| 8 | `sequence_patterns__hh_count_10` | 0.00518 | 0.0797 |
| 9 | `swing_position__swing_pos_240` | 0.00512 | 0.0243 |
| 10 | `ichimoku__price_to_cloud_top` | 0.00475 | 0.0578 |
| 11 | `macd_extended__bars_since_hist_flip` | 0.00464 | 0.0440 |
| 12 | `volume__obv` | 0.00431 | 0.0680 |
| 13 | `volatility__realized_vol_60` | 0.00400 | 0.0880 |
| 14 | `regime__trend_strength_50` | 0.00357 | 0.0313 |
| 15 | `returns__zscore_100` | 0.00308 | 0.0664 |
| 16 | `regime__ret_skew_50` | 0.00294 | 0.0409 |
| 17 | `sequence_patterns__is_nr4` | 0.00291 | 0.0350 |
| 18 | `volatility__atr_28` | 0.00284 | 0.0730 |
| 19 | `trend__macd` | 0.00221 | 0.0892 |
| 20 | `returns__ret_lag_13` | 0.00214 | 0.0251 |
| 21 | `sequence_patterns__trend_structure_20` | 0.00209 | 0.0388 |
| 22 | `momentum__cci_14` | 0.00197 | 0.0490 |
| 23 | `volatility__atr_ratio_200` | 0.00180 | 0.0469 |
| 24 | `ichimoku__chikou_vs_cloud_bot_26` | 0.00154 | 0.0404 |
| 25 | `microstructure__gap_open` | 0.00132 | 0.0820 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns__zscore_100` | 9.11 ⚠️ |
| `returns__cum_ret_50` | 8.75 ⚠️ |
| `regime__trend_strength_50` | 8.56 ⚠️ |
| `ichimoku__chikou_vs_cloud_bot_26` | 8.01 ⚠️ |
| `volatility__atr_28` | 7.60 ⚠️ |
| `volatility__realized_vol_60` | 6.76 ⚠️ |
| `trend__macd` | 6.73 ⚠️ |
| `ichimoku__price_to_cloud_top` | 6.27 ⚠️ |
| `trend__dmn_28` | 5.90 ⚠️ |
| `volatility__bb_width_50` | 4.66 ✅ |
| `volatility__atr_ratio_200` | 3.06 ✅ |
| `swing_position__swing_pos_240` | 2.94 ✅ |
| `volume__mfi_14` | 2.80 ✅ |
| `momentum__cci_14` | 2.76 ✅ |
| `sequence_patterns__trend_structure_20` | 2.73 ✅ |
| `regime__choppiness_14` | 2.42 ✅ |
| `regime__ret_skew_50` | 2.30 ✅ |
| `sequence_patterns__hh_count_10` | 2.04 ✅ |
| `volume__obv` | 1.58 ✅ |
| `sequence_patterns__range_expansion_5_20` | 1.34 ✅ |
| `macd_extended__bars_since_hist_flip` | 1.20 ✅ |
| `returns__ret_lag_13` | 1.19 ✅ |
| `sequence_patterns__is_nr4` | 1.16 ✅ |
| `returns__ret_lag_8` | 1.15 ✅ |
| `microstructure__gap_open` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=25, top_perm=0.02174, top_mi=0.1002, max_vif=9.11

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

![joint_regime_choppiness_14](plots/joint_regime_choppiness_14.png)

![joint_trend_dmn_28](plots/joint_trend_dmn_28.png)

![joint_volume_mfi_14](plots/joint_volume_mfi_14.png)
