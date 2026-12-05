# Feature Lab: mp_20260523_122830_TAO_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `TAO/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **168**
- After MI top-N: **60**
- After permutation importance: **22**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `swing_position__dist_to_high_240` | 0.01406 | 0.0632 |
| 2 | `volatility__realized_vol_30` | 0.01026 | 0.0649 |
| 3 | `sequence_patterns__range_expansion_10_50` | 0.00934 | 0.0571 |
| 4 | `returns__logret_lag_2` | 0.00731 | 0.0424 |
| 5 | `microstructure__cvd_rel_20` | 0.00724 | 0.0249 |
| 6 | `momentum__rsi_50` | 0.00712 | 0.0490 |
| 7 | `regime__choppiness_14` | 0.00644 | 0.0173 |
| 8 | `time__dom_sin` | 0.00596 | 0.0742 |
| 9 | `swing_position__swing_pos_48` | 0.00574 | 0.0301 |
| 10 | `returns__autocorr_1_20` | 0.00554 | 0.1020 |
| 11 | `sequence_patterns__inside_bar_density_20` | 0.00472 | 0.0502 |
| 12 | `sequence_patterns__hl_count_20` | 0.00378 | 0.0969 |
| 13 | `microstructure__true_range_rel` | 0.00314 | 0.0754 |
| 14 | `returns__logret_lag_3` | 0.00307 | 0.0546 |
| 15 | `microstructure__close_position` | 0.00294 | 0.0567 |
| 16 | `swing_position__dist_to_low_120` | 0.00254 | 0.0284 |
| 17 | `ichimoku__cloud_thickness` | 0.00253 | 0.0372 |
| 18 | `volatility__bb_width_20` | 0.00226 | 0.0613 |
| 19 | `sequence_patterns__lh_count_20` | 0.00224 | 0.0381 |
| 20 | `returns__logret_lag_5` | 0.00201 | 0.0270 |
| 21 | `swing_position__dist_to_high_8` | 0.00166 | 0.0219 |
| 22 | `macd_extended__divergence_5` | 0.00153 | 0.1153 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `momentum__rsi_50` | 7.59 ⚠️ |
| `sequence_patterns__hl_count_20` | 5.27 ⚠️ |
| `sequence_patterns__lh_count_20` | 5.12 ⚠️ |
| `swing_position__swing_pos_48` | 4.56 ✅ |
| `volatility__realized_vol_30` | 4.11 ✅ |
| `volatility__bb_width_20` | 3.88 ✅ |
| `swing_position__dist_to_low_120` | 3.10 ✅ |
| `sequence_patterns__inside_bar_density_20` | 2.89 ✅ |
| `microstructure__true_range_rel` | 2.73 ✅ |
| `microstructure__cvd_rel_20` | 2.71 ✅ |
| `swing_position__dist_to_high_8` | 2.50 ✅ |
| `swing_position__dist_to_high_240` | 2.33 ✅ |
| `regime__choppiness_14` | 2.16 ✅ |
| `sequence_patterns__range_expansion_10_50` | 2.13 ✅ |
| `returns__logret_lag_5` | 1.52 ✅ |
| `returns__logret_lag_2` | 1.34 ✅ |
| `returns__logret_lag_3` | 1.34 ✅ |
| `returns__autocorr_1_20` | 1.27 ✅ |
| `ichimoku__cloud_thickness` | 1.26 ✅ |
| `time__dom_sin` | 1.15 ✅ |
| `microstructure__close_position` | 1.15 ✅ |
| `macd_extended__divergence_5` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=22, top_perm=0.01406, top_mi=0.1153, max_vif=7.59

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

![joint_sequence_patterns_range_expansion_10_50](plots/joint_sequence_patterns_range_expansion_10_50.png)

![joint_swing_position_dist_to_high_240](plots/joint_swing_position_dist_to_high_240.png)

![joint_volatility_realized_vol_30](plots/joint_volatility_realized_vol_30.png)
