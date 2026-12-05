# Feature Lab: mp_20260523_122830_TAO_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `TAO/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **166**
- After MI top-N: **60**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ichimoku__chikou_dist` | 0.02485 | 0.0176 |
| 2 | `time__hours_to_friday_8utc` | 0.02127 | 0.0136 |
| 3 | `volume__cmf_20` | 0.01711 | 0.0713 |
| 4 | `swing_position__dist_to_high_16` | 0.01476 | 0.0280 |
| 5 | `time__dom_sin` | 0.01288 | 0.0263 |
| 6 | `volume__obv_change_50` | 0.00915 | 0.0183 |
| 7 | `returns__autocorr_1_20` | 0.00864 | 0.0329 |
| 8 | `sequence_patterns__trend_structure_5` | 0.00614 | 0.0429 |
| 9 | `macd_extended__hist_acceleration` | 0.00587 | 0.0363 |
| 10 | `momentum__cci_28` | 0.00544 | 0.0390 |
| 11 | `multi_timeframe__1d_trend` | 0.00302 | 0.0397 |
| 12 | `sequence_patterns__hl_count_10` | 0.00299 | 0.0252 |
| 13 | `swing_position__dist_to_high_240` | 0.00298 | 0.0430 |
| 14 | `sequence_patterns__same_dir_count_3` | 0.00294 | 0.0403 |
| 15 | `trend__dmn_28` | 0.00291 | 0.0154 |
| 16 | `volatility__realized_vol_60` | 0.00209 | 0.0160 |
| 17 | `time__dow_sin` | 0.00183 | 0.0469 |
| 18 | `swing_position__dist_to_high_12` | 0.00138 | 0.0231 |
| 19 | `time__is_overlap_eu_us` | 0.00114 | 0.1172 |
| 20 | `sequence_patterns__is_wr4` | 0.00075 | 0.0220 |
| 21 | `volatility__gk_vol_10` | 0.00051 | 0.0164 |
| 22 | `macd_extended__divergence_10` | 0.00023 | 0.0461 |
| 23 | `time__is_monday` | 0.00022 | 0.0301 |
| 24 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00015 | 0.0151 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `swing_position__dist_to_high_16` | 6.59 ⚠️ |
| `swing_position__dist_to_high_12` | 5.66 ⚠️ |
| `volatility__gk_vol_10` | 4.06 ✅ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 3.81 ✅ |
| `ichimoku__chikou_dist` | 3.77 ✅ |
| `trend__dmn_28` | 3.52 ✅ |
| `volatility__realized_vol_60` | 2.94 ✅ |
| `macd_extended__hist_acceleration` | 2.36 ✅ |
| `swing_position__dist_to_high_240` | 2.26 ✅ |
| `multi_timeframe__1d_trend` | 2.19 ✅ |
| `time__dow_sin` | 2.06 ✅ |
| `sequence_patterns__hl_count_10` | 2.06 ✅ |
| `volume__cmf_20` | 1.93 ✅ |
| `time__hours_to_friday_8utc` | 1.92 ✅ |
| `momentum__cci_28` | 1.91 ✅ |
| `sequence_patterns__trend_structure_5` | 1.77 ✅ |
| `sequence_patterns__is_wr4` | 1.42 ✅ |
| `returns__autocorr_1_20` | 1.23 ✅ |
| `sequence_patterns__same_dir_count_3` | 1.22 ✅ |
| `macd_extended__divergence_10` | 1.16 ✅ |
| `time__is_monday` | 1.13 ✅ |
| `time__dom_sin` | 1.13 ✅ |
| `time__is_overlap_eu_us` | 1.12 ✅ |
| `volume__obv_change_50` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.02485, top_mi=0.1172, max_vif=6.59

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

![joint_ichimoku_chikou_dist](plots/joint_ichimoku_chikou_dist.png)

![joint_time_hours_to_friday_8utc](plots/joint_time_hours_to_friday_8utc.png)

![joint_volume_cmf_20](plots/joint_volume_cmf_20.png)
