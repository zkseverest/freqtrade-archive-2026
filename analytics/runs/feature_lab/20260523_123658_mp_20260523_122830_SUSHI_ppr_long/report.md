# Feature Lab: mp_20260523_122830_SUSHI_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `SUSHI/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **226**
- After quality filter: **220**
- After correlation prune: **174**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ichimoku__cloud_thickness` | 0.01469 | 0.0345 |
| 2 | `returns__ret_lag_13` | 0.01007 | 0.0413 |
| 3 | `sequence_patterns__same_dir_count_8` | 0.00940 | 0.0403 |
| 4 | `volume__obv` | 0.00908 | 0.0661 |
| 5 | `multi_timeframe__1d_atr_pct` | 0.00617 | 0.0720 |
| 6 | `trend__ema_dist_200` | 0.00387 | 0.0518 |
| 7 | `regime__hurst_50` | 0.00303 | 0.0453 |
| 8 | `sequence_patterns__trend_structure_5` | 0.00265 | 0.0449 |
| 9 | `microstructure__body_ratio` | 0.00256 | 0.0409 |
| 10 | `microstructure__cvd_rel_20` | 0.00230 | 0.0404 |
| 11 | `time__hours_to_friday_8utc` | 0.00132 | 0.0456 |
| 12 | `returns__zscore_50` | 0.00039 | 0.0190 |
| 13 | `regime__is_strong_trend` | 0.00007 | 0.0259 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `trend__ema_dist_200` | 3.48 ✅ |
| `returns__zscore_50` | 3.28 ✅ |
| `microstructure__cvd_rel_20` | 2.70 ✅ |
| `multi_timeframe__1d_atr_pct` | 2.23 ✅ |
| `sequence_patterns__same_dir_count_8` | 1.85 ✅ |
| `sequence_patterns__trend_structure_5` | 1.45 ✅ |
| `regime__is_strong_trend` | 1.22 ✅ |
| `regime__hurst_50` | 1.12 ✅ |
| `microstructure__body_ratio` | 1.12 ✅ |
| `volume__obv` | 1.11 ✅ |
| `ichimoku__cloud_thickness` | 1.07 ✅ |
| `time__hours_to_friday_8utc` | 1.04 ✅ |
| `returns__ret_lag_13` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01469, top_mi=0.0720, max_vif=3.48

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

![joint_ichimoku_cloud_thickness](plots/joint_ichimoku_cloud_thickness.png)

![joint_returns_ret_lag_13](plots/joint_returns_ret_lag_13.png)

![joint_sequence_patterns_same_dir_count_8](plots/joint_sequence_patterns_same_dir_count_8.png)
