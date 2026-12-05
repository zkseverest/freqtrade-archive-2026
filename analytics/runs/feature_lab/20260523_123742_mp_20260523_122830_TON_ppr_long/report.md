# Feature Lab: mp_20260523_122830_TON_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `TON/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **174**
- After MI top-N: **60**
- After permutation importance: **25**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `macd_extended__bars_since_hist_flip` | 0.02076 | 0.0422 |
| 2 | `returns__autocorr_1_50` | 0.01899 | 0.0256 |
| 3 | `returns__autocorr_1_20` | 0.01893 | 0.0231 |
| 4 | `sequence_patterns__inside_bar_density_20` | 0.01815 | 0.0357 |
| 5 | `swing_position__dist_to_high_24` | 0.01702 | 0.0274 |
| 6 | `momentum__roc_20` | 0.01590 | 0.0150 |
| 7 | `swing_position__swing_pos_120` | 0.01478 | 0.0463 |
| 8 | `ichimoku__cloud_thickness` | 0.01175 | 0.0246 |
| 9 | `returns__ret_lag_3` | 0.01114 | 0.0726 |
| 10 | `regime__choppiness_14` | 0.00975 | 0.0186 |
| 11 | `momentum__cci_21` | 0.00928 | 0.0916 |
| 12 | `time__dom_sin` | 0.00738 | 0.0362 |
| 13 | `volume__obv` | 0.00591 | 0.0308 |
| 14 | `macd_extended__hist_energy_20` | 0.00556 | 0.0280 |
| 15 | `sequence_patterns__range_expansion_5_20` | 0.00527 | 0.0373 |
| 16 | `volume__obv_change_10` | 0.00416 | 0.0690 |
| 17 | `macd_extended__signal_zscore_50` | 0.00320 | 0.0246 |
| 18 | `sequence_patterns__dir_signature_8` | 0.00223 | 0.0124 |
| 19 | `microstructure__body_ratio` | 0.00186 | 0.0174 |
| 20 | `time__is_us` | 0.00139 | 0.0173 |
| 21 | `sequence_patterns__ll_count_10` | 0.00121 | 0.0111 |
| 22 | `sequence_patterns__inside_bar_density_10` | 0.00116 | 0.0147 |
| 23 | `sequence_patterns__lh_count_5` | 0.00092 | 0.0650 |
| 24 | `momentum__stoch_d_14` | 0.00049 | 0.0282 |
| 25 | `sequence_patterns__hh_count_20` | 0.00048 | 0.0627 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `momentum__stoch_d_14` | 4.19 ✅ |
| `swing_position__dist_to_high_24` | 3.62 ✅ |
| `macd_extended__signal_zscore_50` | 3.44 ✅ |
| `momentum__roc_20` | 3.24 ✅ |
| `sequence_patterns__hh_count_20` | 3.18 ✅ |
| `swing_position__swing_pos_120` | 2.91 ✅ |
| `sequence_patterns__ll_count_10` | 2.83 ✅ |
| `sequence_patterns__inside_bar_density_10` | 2.17 ✅ |
| `sequence_patterns__inside_bar_density_20` | 2.12 ✅ |
| `macd_extended__hist_energy_20` | 2.09 ✅ |
| `sequence_patterns__lh_count_5` | 1.96 ✅ |
| `momentum__cci_21` | 1.73 ✅ |
| `returns__autocorr_1_20` | 1.58 ✅ |
| `sequence_patterns__range_expansion_5_20` | 1.58 ✅ |
| `returns__autocorr_1_50` | 1.57 ✅ |
| `regime__choppiness_14` | 1.55 ✅ |
| `returns__ret_lag_3` | 1.54 ✅ |
| `sequence_patterns__dir_signature_8` | 1.40 ✅ |
| `volume__obv` | 1.26 ✅ |
| `time__is_us` | 1.24 ✅ |
| `macd_extended__bars_since_hist_flip` | 1.22 ✅ |
| `ichimoku__cloud_thickness` | 1.16 ✅ |
| `volume__obv_change_10` | 1.16 ✅ |
| `time__dom_sin` | 1.13 ✅ |
| `microstructure__body_ratio` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=25, top_perm=0.02076, top_mi=0.0916, max_vif=4.19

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

![joint_macd_extended_bars_since_hist_flip](plots/joint_macd_extended_bars_since_hist_flip.png)

![joint_returns_autocorr_1_20](plots/joint_returns_autocorr_1_20.png)

![joint_returns_autocorr_1_50](plots/joint_returns_autocorr_1_50.png)
