# Feature Lab: mp_20260523_122830_ETH_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **173**
- After MI top-N: **60**
- After permutation importance: **23**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `regime__hurst_50` | 0.02301 | 0.0578 |
| 2 | `volume__vol_zscore_50` | 0.02039 | 0.0549 |
| 3 | `momentum__cci_14` | 0.01495 | 0.0496 |
| 4 | `swing_position__swing_pos_16` | 0.01033 | 0.0738 |
| 5 | `macd_extended__hist_acceleration` | 0.00878 | 0.0407 |
| 6 | `multi_timeframe__4h_price_vs_ema200` | 0.00838 | 0.0636 |
| 7 | `returns__logret_lag_3` | 0.00672 | 0.0884 |
| 8 | `regime__trend_strength_100` | 0.00483 | 0.0602 |
| 9 | `volume__obv_change_50` | 0.00474 | 0.0417 |
| 10 | `multi_timeframe__1d_atr_pct` | 0.00466 | 0.0922 |
| 11 | `returns__autocorr_1_50` | 0.00387 | 0.0474 |
| 12 | `sequence_patterns__trend_structure_5` | 0.00340 | 0.0396 |
| 13 | `sequence_patterns__inside_bar_density_10` | 0.00329 | 0.0532 |
| 14 | `volume__vol_ratio_20` | 0.00194 | 0.0606 |
| 15 | `time__is_monday` | 0.00171 | 0.0651 |
| 16 | `swing_position__dist_to_high_48` | 0.00151 | 0.0334 |
| 17 | `sequence_patterns__same_dir_count_8` | 0.00148 | 0.0300 |
| 18 | `swing_position__dist_to_low_12` | 0.00130 | 0.0342 |
| 19 | `returns__ret_lag_13` | 0.00070 | 0.0535 |
| 20 | `time__is_overlap_eu_us` | 0.00055 | 0.0349 |
| 21 | `sequence_patterns__hh_count_20` | 0.00029 | 0.0467 |
| 22 | `time__is_weekend` | 0.00011 | 0.0696 |
| 23 | `sequence_patterns__is_nr4` | 0.00001 | 0.0619 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volume__vol_ratio_20` | 8.47 ⚠️ |
| `volume__vol_zscore_50` | 8.14 ⚠️ |
| `multi_timeframe__4h_price_vs_ema200` | 5.20 ⚠️ |
| `swing_position__swing_pos_16` | 4.08 ✅ |
| `swing_position__dist_to_low_12` | 3.89 ✅ |
| `multi_timeframe__1d_atr_pct` | 3.38 ✅ |
| `regime__trend_strength_100` | 2.83 ✅ |
| `sequence_patterns__hh_count_20` | 1.98 ✅ |
| `momentum__cci_14` | 1.91 ✅ |
| `macd_extended__hist_acceleration` | 1.90 ✅ |
| `swing_position__dist_to_high_48` | 1.83 ✅ |
| `regime__hurst_50` | 1.83 ✅ |
| `sequence_patterns__trend_structure_5` | 1.79 ✅ |
| `sequence_patterns__same_dir_count_8` | 1.79 ✅ |
| `returns__autocorr_1_50` | 1.64 ✅ |
| `volume__obv_change_50` | 1.58 ✅ |
| `time__is_weekend` | 1.44 ✅ |
| `returns__logret_lag_3` | 1.40 ✅ |
| `time__is_overlap_eu_us` | 1.38 ✅ |
| `sequence_patterns__inside_bar_density_10` | 1.34 ✅ |
| `time__is_monday` | 1.30 ✅ |
| `returns__ret_lag_13` | 1.25 ✅ |
| `sequence_patterns__is_nr4` | 1.19 ✅ |

## Decision

**MODEL_LAB** — final=23, top_perm=0.02301, top_mi=0.0922, max_vif=8.47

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

![joint_momentum_cci_14](plots/joint_momentum_cci_14.png)

![joint_regime_hurst_50](plots/joint_regime_hurst_50.png)

![joint_volume_vol_zscore_50](plots/joint_volume_vol_zscore_50.png)
