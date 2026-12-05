# Feature Lab: mp_20260523_115604_IOTA_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `IOTA/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **65**
- After MI top-N: **65**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `multi_timeframe_agg_range` | 0.00946 | 0.4142 |
| 2 | `time_agg_min` | 0.00743 | 0.0235 |
| 3 | `multi_timeframe_agg_min` | 0.00699 | 0.1049 |
| 4 | `trend_agg_min` | 0.00660 | 0.0000 |
| 5 | `trend_agg_range` | 0.00616 | 0.0227 |
| 6 | `volume_agg_max` | 0.00599 | 0.0000 |
| 7 | `regime_pca_pc1` | 0.00302 | 0.0165 |
| 8 | `time_agg_range` | 0.00301 | 0.0210 |
| 9 | `volatility_agg_range` | 0.00252 | 0.0000 |
| 10 | `returns_agg_range` | 0.00169 | 0.0000 |
| 11 | `microstructure_agg_min` | 0.00133 | 0.0106 |
| 12 | `multi_timeframe_pca_pc1` | 0.00129 | 0.0709 |
| 13 | `sequence_patterns_agg_std` | 0.00117 | 0.0000 |
| 14 | `macd_extended_agg_range` | 0.00115 | 0.0006 |
| 15 | `volume_pca_pc2` | 0.00109 | 0.0000 |
| 16 | `macd_extended_pca_pc2` | 0.00102 | 0.0045 |
| 17 | `microstructure_pca_pc1` | 0.00073 | 0.0000 |
| 18 | `microstructure_pca_pc2` | 0.00072 | 0.0097 |
| 19 | `swing_position_pca_pc1` | 0.00067 | 0.0003 |
| 20 | `momentum_agg_max` | 0.00060 | 0.0200 |
| 21 | `regime_pca_pc2` | 0.00032 | 0.0212 |
| 22 | `volume_pca_pc1` | 0.00030 | 0.0047 |
| 23 | `swing_position_agg_std` | 0.00030 | 0.0060 |
| 24 | `returns_pca_pc2` | 0.00023 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `swing_position_pca_pc1` | 9.66 ⚠️ |
| `volume_pca_pc2` | 8.47 ⚠️ |
| `multi_timeframe_pca_pc1` | 6.49 ⚠️ |
| `multi_timeframe_agg_range` | 5.49 ⚠️ |
| `momentum_agg_max` | 5.17 ⚠️ |
| `regime_pca_pc1` | 5.09 ⚠️ |
| `volume_agg_max` | 4.43 ✅ |
| `microstructure_pca_pc1` | 3.88 ✅ |
| `microstructure_pca_pc2` | 3.31 ✅ |
| `trend_agg_range` | 3.28 ✅ |
| `macd_extended_pca_pc2` | 3.28 ✅ |
| `regime_pca_pc2` | 3.28 ✅ |
| `multi_timeframe_agg_min` | 3.13 ✅ |
| `microstructure_agg_min` | 2.61 ✅ |
| `trend_agg_min` | 2.25 ✅ |
| `volatility_agg_range` | 2.17 ✅ |
| `returns_agg_range` | 1.72 ✅ |
| `volume_pca_pc1` | 1.56 ✅ |
| `swing_position_agg_std` | 1.40 ✅ |
| `macd_extended_agg_range` | 1.39 ✅ |
| `returns_pca_pc2` | 1.30 ✅ |
| `sequence_patterns_agg_std` | 1.27 ✅ |
| `time_agg_min` | 1.09 ✅ |
| `time_agg_range` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.00946, top_mi=0.4142, max_vif=9.66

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

![joint_multi_timeframe_agg_min](plots/joint_multi_timeframe_agg_min.png)

![joint_multi_timeframe_agg_range](plots/joint_multi_timeframe_agg_range.png)

![joint_time_agg_min](plots/joint_time_agg_min.png)
