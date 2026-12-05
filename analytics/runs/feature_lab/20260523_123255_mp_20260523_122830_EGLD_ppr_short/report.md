# Feature Lab: mp_20260523_122830_EGLD_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `EGLD/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **221**
- After correlation prune: **178**
- After MI top-N: **60**
- After permutation importance: **21**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `swing_position__swing_pos_48` | 0.02103 | 0.0247 |
| 2 | `volatility__gk_vol_10` | 0.01641 | 0.0748 |
| 3 | `volume__eom_14` | 0.01357 | 0.0320 |
| 4 | `returns__zscore_20` | 0.01272 | 0.0881 |
| 5 | `returns__cum_ret_5` | 0.01262 | 0.0456 |
| 6 | `swing_position__dist_to_high_8` | 0.01258 | 0.0576 |
| 7 | `returns__ret_lag_8` | 0.01148 | 0.0484 |
| 8 | `volume__obv_change_50` | 0.00854 | 0.0290 |
| 9 | `volatility__atr_ratio_50` | 0.00489 | 0.0301 |
| 10 | `ichimoku__price_vs_cloud` | 0.00381 | 0.0211 |
| 11 | `multi_timeframe__1d_trend` | 0.00361 | 0.0579 |
| 12 | `trend__dmn_14` | 0.00314 | 0.0303 |
| 13 | `volume__mfi_14` | 0.00253 | 0.0541 |
| 14 | `volume__obv_change_10` | 0.00222 | 0.0228 |
| 15 | `sequence_patterns__same_dir_count_3` | 0.00150 | 0.0528 |
| 16 | `volatility__gk_vol_30` | 0.00107 | 0.0591 |
| 17 | `trend__ema_dist_10` | 0.00100 | 0.0917 |
| 18 | `volume__obv` | 0.00065 | 0.0370 |
| 19 | `volatility__realized_vol_30` | 0.00033 | 0.0428 |
| 20 | `returns__autocorr_1_20` | 0.00021 | 0.0348 |
| 21 | `sequence_patterns__trend_structure_5` | 0.00002 | 0.0333 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `trend__ema_dist_10` | 8.89 ⚠️ |
| `swing_position__swing_pos_48` | 8.00 ⚠️ |
| `returns__zscore_20` | 6.63 ⚠️ |
| `trend__dmn_14` | 4.91 ✅ |
| `returns__cum_ret_5` | 4.86 ✅ |
| `ichimoku__price_vs_cloud` | 4.68 ✅ |
| `volatility__realized_vol_30` | 4.33 ✅ |
| `volume__mfi_14` | 3.34 ✅ |
| `volatility__gk_vol_30` | 3.24 ✅ |
| `swing_position__dist_to_high_8` | 2.78 ✅ |
| `volatility__gk_vol_10` | 2.68 ✅ |
| `sequence_patterns__trend_structure_5` | 2.24 ✅ |
| `volume__eom_14` | 2.15 ✅ |
| `volatility__atr_ratio_50` | 2.04 ✅ |
| `volume__obv_change_10` | 1.78 ✅ |
| `volume__obv_change_50` | 1.51 ✅ |
| `returns__ret_lag_8` | 1.40 ✅ |
| `multi_timeframe__1d_trend` | 1.33 ✅ |
| `volume__obv` | 1.33 ✅ |
| `returns__autocorr_1_20` | 1.25 ✅ |
| `sequence_patterns__same_dir_count_3` | 1.21 ✅ |

## Decision

**MODEL_LAB** — final=21, top_perm=0.02103, top_mi=0.0917, max_vif=8.89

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

![joint_swing_position_swing_pos_48](plots/joint_swing_position_swing_pos_48.png)

![joint_volatility_gk_vol_10](plots/joint_volatility_gk_vol_10.png)

![joint_volume_eom_14](plots/joint_volume_eom_14.png)
