# Feature Lab: mp_20260523_122830_BCH_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `BCH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **219**
- After correlation prune: **175**
- After MI top-N: **60**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `momentum__cci_14` | 0.03280 | 0.0473 |
| 2 | `volume__cmf_50` | 0.02046 | 0.0419 |
| 3 | `ichimoku__chikou_dist` | 0.01769 | 0.0381 |
| 4 | `ichimoku__chikou_vs_cloud_top_26` | 0.00885 | 0.0572 |
| 5 | `sequence_patterns__trend_structure_5` | 0.00841 | 0.0306 |
| 6 | `volatility__bb_width_50` | 0.00626 | 0.0179 |
| 7 | `returns__ret_lag_2` | 0.00585 | 0.0616 |
| 8 | `returns__autocorr_1_50` | 0.00534 | 0.0362 |
| 9 | `time__is_weekend` | 0.00531 | 0.0185 |
| 10 | `momentum__roc_20` | 0.00488 | 0.0483 |
| 11 | `trend__macd` | 0.00433 | 0.0194 |
| 12 | `time__is_sunday` | 0.00421 | 0.0353 |
| 13 | `momentum__cci_21` | 0.00414 | 0.0702 |
| 14 | `volume__obv_change_50` | 0.00329 | 0.0534 |
| 15 | `swing_position__dist_to_high_240` | 0.00329 | 0.0259 |
| 16 | `swing_position__dist_to_high_48` | 0.00311 | 0.0272 |
| 17 | `multi_timeframe__4h_adx` | 0.00288 | 0.0788 |
| 18 | `time__is_overlap_eu_us` | 0.00246 | 0.0449 |
| 19 | `time__month_cos` | 0.00236 | 0.0187 |
| 20 | `sequence_patterns__hl_count_10` | 0.00205 | 0.0877 |
| 21 | `returns__logret_lag_3` | 0.00195 | 0.0682 |
| 22 | `sequence_patterns__range_expansion_10_50` | 0.00159 | 0.0185 |
| 23 | `microstructure__cvd_rel_20` | 0.00110 | 0.0189 |
| 24 | `sequence_patterns__lh_count_5` | 0.00048 | 0.0617 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `trend__macd` | 9.24 ⚠️ |
| `sequence_patterns__trend_structure_5` | 7.95 ⚠️ |
| `sequence_patterns__lh_count_5` | 6.64 ⚠️ |
| `momentum__roc_20` | 6.10 ⚠️ |
| `ichimoku__chikou_dist` | 4.21 ✅ |
| `momentum__cci_14` | 3.74 ✅ |
| `swing_position__dist_to_high_48` | 3.61 ✅ |
| `momentum__cci_21` | 3.45 ✅ |
| `microstructure__cvd_rel_20` | 3.02 ✅ |
| `ichimoku__chikou_vs_cloud_top_26` | 2.92 ✅ |
| `time__is_weekend` | 2.34 ✅ |
| `time__is_sunday` | 2.03 ✅ |
| `sequence_patterns__hl_count_10` | 1.99 ✅ |
| `swing_position__dist_to_high_240` | 1.95 ✅ |
| `volatility__bb_width_50` | 1.77 ✅ |
| `sequence_patterns__range_expansion_10_50` | 1.69 ✅ |
| `volume__cmf_50` | 1.51 ✅ |
| `returns__logret_lag_3` | 1.34 ✅ |
| `multi_timeframe__4h_adx` | 1.31 ✅ |
| `returns__ret_lag_2` | 1.31 ✅ |
| `returns__autocorr_1_50` | 1.22 ✅ |
| `volume__obv_change_50` | 1.13 ✅ |
| `time__month_cos` | 1.11 ✅ |
| `time__is_overlap_eu_us` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.03280, top_mi=0.0877, max_vif=9.24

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

![joint_momentum_cci_14](plots/joint_momentum_cci_14.png)

![joint_volume_cmf_50](plots/joint_volume_cmf_50.png)
