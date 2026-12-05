# Feature Lab: mp_20260523_122830_BAND_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `BAND/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **221**
- After correlation prune: **176**
- After MI top-N: **60**
- After permutation importance: **25**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `returns__autocorr_1_50` | 0.02768 | 0.0434 |
| 2 | `macd_extended__bars_since_macd_zero_cross` | 0.02266 | 0.0249 |
| 3 | `volume__mfi_14` | 0.02086 | 0.0342 |
| 4 | `regime__ret_kurt_50` | 0.01841 | 0.0476 |
| 5 | `trend__dmn_14` | 0.01184 | 0.0253 |
| 6 | `time__hours_to_friday_8utc` | 0.00974 | 0.0800 |
| 7 | `returns__ret_lag_3` | 0.00909 | 0.0451 |
| 8 | `microstructure__true_range_rel` | 0.00878 | 0.0484 |
| 9 | `returns__cum_ret_5` | 0.00793 | 0.0378 |
| 10 | `ichimoku__price_vs_tenkan` | 0.00737 | 0.0187 |
| 11 | `time__hour_cos` | 0.00647 | 0.0215 |
| 12 | `volume__obv` | 0.00403 | 0.0768 |
| 13 | `sequence_patterns__same_dir_count_3` | 0.00363 | 0.0779 |
| 14 | `multi_timeframe__1d_trend` | 0.00338 | 0.0246 |
| 15 | `time__hour_sin` | 0.00291 | 0.0562 |
| 16 | `regime__vol_regime` | 0.00271 | 0.0338 |
| 17 | `sequence_patterns__trend_structure_10` | 0.00243 | 0.0231 |
| 18 | `regime__trend_strength_100` | 0.00243 | 0.0623 |
| 19 | `trend__supertrend_dir` | 0.00214 | 0.0804 |
| 20 | `swing_position__swing_pos_240` | 0.00213 | 0.0506 |
| 21 | `volume__vol_ratio_20` | 0.00163 | 0.0259 |
| 22 | `regime__ret_skew_50` | 0.00158 | 0.0180 |
| 23 | `regime__hurst_50` | 0.00087 | 0.0281 |
| 24 | `time__is_monday` | 0.00077 | 0.0216 |
| 25 | `sequence_patterns__is_wr7` | 0.00056 | 0.0478 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `swing_position__swing_pos_240` | 3.54 ✅ |
| `trend__dmn_14` | 3.29 ✅ |
| `ichimoku__price_vs_tenkan` | 3.22 ✅ |
| `sequence_patterns__trend_structure_10` | 3.16 ✅ |
| `regime__trend_strength_100` | 3.09 ✅ |
| `volume__mfi_14` | 2.98 ✅ |
| `returns__cum_ret_5` | 2.76 ✅ |
| `microstructure__true_range_rel` | 2.28 ✅ |
| `trend__supertrend_dir` | 1.96 ✅ |
| `multi_timeframe__1d_trend` | 1.79 ✅ |
| `volume__obv` | 1.76 ✅ |
| `regime__vol_regime` | 1.75 ✅ |
| `volume__vol_ratio_20` | 1.71 ✅ |
| `regime__hurst_50` | 1.67 ✅ |
| `returns__ret_lag_3` | 1.59 ✅ |
| `returns__autocorr_1_50` | 1.58 ✅ |
| `sequence_patterns__is_wr7` | 1.49 ✅ |
| `regime__ret_skew_50` | 1.35 ✅ |
| `macd_extended__bars_since_macd_zero_cross` | 1.27 ✅ |
| `sequence_patterns__same_dir_count_3` | 1.24 ✅ |
| `time__hours_to_friday_8utc` | 1.24 ✅ |
| `time__hour_cos` | 1.17 ✅ |
| `time__hour_sin` | 1.16 ✅ |
| `regime__ret_kurt_50` | 1.13 ✅ |
| `time__is_monday` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=25, top_perm=0.02768, top_mi=0.0804, max_vif=3.54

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

![joint_macd_extended_bars_since_macd_zero_cross](plots/joint_macd_extended_bars_since_macd_zero_cross.png)

![joint_returns_autocorr_1_50](plots/joint_returns_autocorr_1_50.png)

![joint_volume_mfi_14](plots/joint_volume_mfi_14.png)
