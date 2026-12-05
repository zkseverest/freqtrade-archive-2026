# Feature Lab: mp_20260523_122830_TRX_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `TRX/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **216**
- After correlation prune: **167**
- After MI top-N: **60**
- After permutation importance: **23**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume__obv_change_50` | 0.02125 | 0.0323 |
| 2 | `sequence_patterns__range_expansion_5_20` | 0.02122 | 0.0435 |
| 3 | `sequence_patterns__close_pos_in_3_range` | 0.02059 | 0.0263 |
| 4 | `returns__ret_lag_5` | 0.02027 | 0.0336 |
| 5 | `time__dow_sin` | 0.00972 | 0.0158 |
| 6 | `volatility__atr_ratio_200` | 0.00854 | 0.0507 |
| 7 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00840 | 0.0561 |
| 8 | `volume__obv_change_10` | 0.00827 | 0.0642 |
| 9 | `macd_extended__bars_since_hist_flip` | 0.00809 | 0.0181 |
| 10 | `swing_position__dist_to_low_240` | 0.00757 | 0.0272 |
| 11 | `time__hour_cos` | 0.00695 | 0.0401 |
| 12 | `returns__logret_lag_8` | 0.00614 | 0.0664 |
| 13 | `time__hour_sin` | 0.00380 | 0.0217 |
| 14 | `volume__obv` | 0.00348 | 0.0572 |
| 15 | `returns__autocorr_1_20` | 0.00311 | 0.0574 |
| 16 | `regime__trend_strength_50` | 0.00259 | 0.0179 |
| 17 | `macd_extended__price_macd_corr_20` | 0.00242 | 0.0563 |
| 18 | `microstructure__open_position` | 0.00215 | 0.0281 |
| 19 | `sequence_patterns__trend_structure_20` | 0.00208 | 0.0411 |
| 20 | `sequence_patterns__inside_bar_density_10` | 0.00039 | 0.0395 |
| 21 | `volume__vol_zscore_100` | 0.00028 | 0.0221 |
| 22 | `time__is_sunday` | 0.00026 | 0.0179 |
| 23 | `time__is_asia` | 0.00019 | 0.0350 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe__1d_vs_1h_atr_ratio` | 7.33 ⚠️ |
| `volatility__atr_ratio_200` | 7.09 ⚠️ |
| `time__is_asia` | 3.96 ✅ |
| `time__hour_sin` | 2.78 ✅ |
| `time__hour_cos` | 2.10 ✅ |
| `swing_position__dist_to_low_240` | 1.92 ✅ |
| `regime__trend_strength_50` | 1.60 ✅ |
| `volume__vol_zscore_100` | 1.58 ✅ |
| `sequence_patterns__trend_structure_20` | 1.48 ✅ |
| `sequence_patterns__range_expansion_5_20` | 1.43 ✅ |
| `time__dow_sin` | 1.32 ✅ |
| `time__is_sunday` | 1.31 ✅ |
| `volume__obv` | 1.31 ✅ |
| `macd_extended__bars_since_hist_flip` | 1.30 ✅ |
| `macd_extended__price_macd_corr_20` | 1.30 ✅ |
| `returns__logret_lag_8` | 1.17 ✅ |
| `returns__autocorr_1_20` | 1.16 ✅ |
| `microstructure__open_position` | 1.15 ✅ |
| `returns__ret_lag_5` | 1.15 ✅ |
| `volume__obv_change_50` | 1.12 ✅ |
| `sequence_patterns__close_pos_in_3_range` | 1.12 ✅ |
| `sequence_patterns__inside_bar_density_10` | 1.11 ✅ |
| `volume__obv_change_10` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=23, top_perm=0.02125, top_mi=0.0664, max_vif=7.33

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

![joint_sequence_patterns_close_pos_in_3_range](plots/joint_sequence_patterns_close_pos_in_3_range.png)

![joint_sequence_patterns_range_expansion_5_20](plots/joint_sequence_patterns_range_expansion_5_20.png)

![joint_volume_obv_change_50](plots/joint_volume_obv_change_50.png)
