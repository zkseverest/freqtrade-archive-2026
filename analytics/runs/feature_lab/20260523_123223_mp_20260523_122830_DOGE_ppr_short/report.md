# Feature Lab: mp_20260523_122830_DOGE_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `DOGE/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **218**
- After correlation prune: **169**
- After MI top-N: **60**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `returns__zscore_20` | 0.02066 | 0.0239 |
| 2 | `time__dom_sin` | 0.01669 | 0.0590 |
| 3 | `swing_position__dist_to_high_8` | 0.01332 | 0.0893 |
| 4 | `time__hours_to_friday_8utc` | 0.01227 | 0.0420 |
| 5 | `volatility__atr_ratio_200` | 0.01106 | 0.0212 |
| 6 | `regime__choppiness_14` | 0.00889 | 0.0460 |
| 7 | `volatility__bb_width_50` | 0.00788 | 0.0711 |
| 8 | `regime__trend_strength_50` | 0.00722 | 0.0667 |
| 9 | `volatility__realized_vol_60` | 0.00673 | 0.0721 |
| 10 | `sequence_patterns__trend_structure_20` | 0.00615 | 0.0279 |
| 11 | `swing_position__swing_pos_120` | 0.00566 | 0.0359 |
| 12 | `volume__mfi_14` | 0.00519 | 0.0232 |
| 13 | `sequence_patterns__inside_bar_density_10` | 0.00452 | 0.0348 |
| 14 | `macd_extended__hist_energy_20` | 0.00451 | 0.0396 |
| 15 | `volume__obv` | 0.00359 | 0.0383 |
| 16 | `sequence_patterns__close_pos_in_3_range` | 0.00325 | 0.0343 |
| 17 | `returns__autocorr_1_20` | 0.00315 | 0.0730 |
| 18 | `ichimoku__chikou_above_price` | 0.00205 | 0.0211 |
| 19 | `time__is_sunday` | 0.00083 | 0.0574 |
| 20 | `sequence_patterns__outside_bar_density_20` | 0.00063 | 0.0202 |
| 21 | `time__is_monday` | 0.00062 | 0.0322 |
| 22 | `macd_extended__divergence_10` | 0.00050 | 0.0493 |
| 23 | `sequence_patterns__hl_count_10` | 0.00026 | 0.0340 |
| 24 | `time__is_overlap_eu_us` | 0.00022 | 0.0355 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns__zscore_20` | 6.05 ⚠️ |
| `regime__trend_strength_50` | 3.98 ✅ |
| `volume__mfi_14` | 3.82 ✅ |
| `volatility__bb_width_50` | 3.41 ✅ |
| `swing_position__swing_pos_120` | 3.26 ✅ |
| `swing_position__dist_to_high_8` | 3.16 ✅ |
| `sequence_patterns__hl_count_10` | 3.05 ✅ |
| `macd_extended__hist_energy_20` | 3.02 ✅ |
| `volatility__realized_vol_60` | 2.91 ✅ |
| `sequence_patterns__trend_structure_20` | 2.89 ✅ |
| `volatility__atr_ratio_200` | 2.70 ✅ |
| `ichimoku__chikou_above_price` | 2.25 ✅ |
| `regime__choppiness_14` | 1.94 ✅ |
| `volume__obv` | 1.38 ✅ |
| `time__hours_to_friday_8utc` | 1.38 ✅ |
| `sequence_patterns__inside_bar_density_10` | 1.37 ✅ |
| `time__is_sunday` | 1.36 ✅ |
| `macd_extended__divergence_10` | 1.33 ✅ |
| `returns__autocorr_1_20` | 1.28 ✅ |
| `sequence_patterns__close_pos_in_3_range` | 1.28 ✅ |
| `time__is_monday` | 1.25 ✅ |
| `sequence_patterns__outside_bar_density_20` | 1.19 ✅ |
| `time__dom_sin` | 1.16 ✅ |
| `time__is_overlap_eu_us` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.02066, top_mi=0.0893, max_vif=6.05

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

![joint_returns_zscore_20](plots/joint_returns_zscore_20.png)

![joint_swing_position_dist_to_high_8](plots/joint_swing_position_dist_to_high_8.png)

![joint_time_dom_sin](plots/joint_time_dom_sin.png)
