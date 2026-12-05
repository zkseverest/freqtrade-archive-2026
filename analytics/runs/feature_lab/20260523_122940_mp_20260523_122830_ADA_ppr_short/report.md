# Feature Lab: mp_20260523_122830_ADA_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ADA/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **175**
- After MI top-N: **60**
- After permutation importance: **25**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `sequence_patterns__trend_structure_20` | 0.02024 | 0.0335 |
| 2 | `volatility__realized_vol_10` | 0.01368 | 0.0886 |
| 3 | `volatility__realized_vol_60` | 0.01097 | 0.0758 |
| 4 | `volume__cmf_20` | 0.01022 | 0.0616 |
| 5 | `swing_position__dist_to_high_120` | 0.00994 | 0.0396 |
| 6 | `volatility__bb_width_50` | 0.00792 | 0.0272 |
| 7 | `macd_extended__bars_since_hist_flip` | 0.00766 | 0.0354 |
| 8 | `returns__autocorr_1_20` | 0.00617 | 0.0538 |
| 9 | `swing_position__dist_to_high_240` | 0.00578 | 0.0347 |
| 10 | `sequence_patterns__ll_count_10` | 0.00556 | 0.0379 |
| 11 | `trend__ema_dist_50` | 0.00512 | 0.0338 |
| 12 | `swing_position__dist_to_high_8` | 0.00486 | 0.0314 |
| 13 | `time__hours_to_friday_8utc` | 0.00425 | 0.0738 |
| 14 | `multi_timeframe__1d_vs_1h_atr_ratio` | 0.00398 | 0.0673 |
| 15 | `multi_timeframe__1d_atr_pct` | 0.00332 | 0.0292 |
| 16 | `sequence_patterns__dir_signature_4` | 0.00292 | 0.1367 |
| 17 | `volume__vol_zscore_100` | 0.00272 | 0.0273 |
| 18 | `microstructure__gap_open` | 0.00240 | 0.0343 |
| 19 | `trend__dmn_14` | 0.00156 | 0.0881 |
| 20 | `time__month_sin` | 0.00146 | 0.0395 |
| 21 | `microstructure__cvd_rel_20` | 0.00138 | 0.0205 |
| 22 | `swing_position__swing_pos_48` | 0.00104 | 0.0580 |
| 23 | `sequence_patterns__inside_bar_density_10` | 0.00100 | 0.0535 |
| 24 | `microstructure__gap_filled` | 0.00055 | 0.0568 |
| 25 | `ichimoku__price_to_cloud_bot` | 0.00054 | 0.0974 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `trend__ema_dist_50` | 7.91 ⚠️ |
| `trend__dmn_14` | 6.46 ⚠️ |
| `ichimoku__price_to_cloud_bot` | 6.09 ⚠️ |
| `swing_position__swing_pos_48` | 5.68 ⚠️ |
| `multi_timeframe__1d_atr_pct` | 4.28 ✅ |
| `volatility__realized_vol_60` | 4.26 ✅ |
| `volatility__realized_vol_10` | 3.73 ✅ |
| `microstructure__gap_filled` | 3.53 ✅ |
| `microstructure__gap_open` | 3.46 ✅ |
| `multi_timeframe__1d_vs_1h_atr_ratio` | 3.45 ✅ |
| `sequence_patterns__trend_structure_20` | 3.04 ✅ |
| `volatility__bb_width_50` | 2.95 ✅ |
| `swing_position__dist_to_high_240` | 2.89 ✅ |
| `sequence_patterns__ll_count_10` | 2.75 ✅ |
| `microstructure__cvd_rel_20` | 2.69 ✅ |
| `swing_position__dist_to_high_120` | 2.66 ✅ |
| `swing_position__dist_to_high_8` | 2.47 ✅ |
| `volume__cmf_20` | 1.80 ✅ |
| `time__month_sin` | 1.68 ✅ |
| `volume__vol_zscore_100` | 1.47 ✅ |
| `sequence_patterns__inside_bar_density_10` | 1.30 ✅ |
| `sequence_patterns__dir_signature_4` | 1.26 ✅ |
| `returns__autocorr_1_20` | 1.18 ✅ |
| `macd_extended__bars_since_hist_flip` | 1.15 ✅ |
| `time__hours_to_friday_8utc` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=25, top_perm=0.02024, top_mi=0.1367, max_vif=7.91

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

![joint_sequence_patterns_trend_structure_20](plots/joint_sequence_patterns_trend_structure_20.png)

![joint_volatility_realized_vol_10](plots/joint_volatility_realized_vol_10.png)

![joint_volatility_realized_vol_60](plots/joint_volatility_realized_vol_60.png)
