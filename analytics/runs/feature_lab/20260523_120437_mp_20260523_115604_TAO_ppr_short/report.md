# Feature Lab: mp_20260523_115604_TAO_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `TAO/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **63**
- After MI top-N: **63**
- After permutation importance: **22**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `microstructure_agg_max` | 0.02084 | 0.0000 |
| 2 | `time_agg_range` | 0.02052 | 0.0000 |
| 3 | `sequence_patterns_agg_mean` | 0.01467 | 0.0925 |
| 4 | `volume_pca_pc1` | 0.01144 | 0.0000 |
| 5 | `swing_position_agg_min` | 0.00993 | 0.0171 |
| 6 | `microstructure_agg_range` | 0.00990 | 0.0124 |
| 7 | `macd_extended_agg_range` | 0.00821 | 0.0000 |
| 8 | `swing_position_agg_mean` | 0.00774 | 0.0311 |
| 9 | `regime_agg_max` | 0.00633 | 0.0000 |
| 10 | `multi_timeframe_pca_pc2` | 0.00618 | 0.0000 |
| 11 | `regime_pca_pc1` | 0.00611 | 0.0000 |
| 12 | `trend_agg_range` | 0.00565 | 0.0000 |
| 13 | `returns_agg_min` | 0.00391 | 0.0000 |
| 14 | `ichimoku_pca_pc1` | 0.00319 | 0.0000 |
| 15 | `volume_pca_pc2` | 0.00298 | 0.0095 |
| 16 | `sequence_patterns_agg_min` | 0.00281 | 0.0165 |
| 17 | `time_pca_pc2` | 0.00195 | 0.0000 |
| 18 | `macd_extended_agg_min` | 0.00181 | 0.0000 |
| 19 | `volatility_agg_range` | 0.00140 | 0.0223 |
| 20 | `time_agg_min` | 0.00071 | 0.0000 |
| 21 | `sequence_patterns_agg_range` | 0.00067 | 0.0229 |
| 22 | `volume_agg_max` | 0.00065 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `regime_pca_pc1` | 7.32 ⚠️ |
| `ichimoku_pca_pc1` | 6.73 ⚠️ |
| `volume_pca_pc2` | 5.86 ⚠️ |
| `trend_agg_range` | 4.25 ✅ |
| `returns_agg_min` | 4.21 ✅ |
| `microstructure_agg_range` | 4.09 ✅ |
| `regime_agg_max` | 3.62 ✅ |
| `swing_position_agg_min` | 3.54 ✅ |
| `microstructure_agg_max` | 3.43 ✅ |
| `macd_extended_agg_min` | 3.40 ✅ |
| `volatility_agg_range` | 3.11 ✅ |
| `volume_agg_max` | 2.69 ✅ |
| `sequence_patterns_agg_min` | 2.32 ✅ |
| `multi_timeframe_pca_pc2` | 2.22 ✅ |
| `swing_position_agg_mean` | 1.72 ✅ |
| `time_pca_pc2` | 1.69 ✅ |
| `time_agg_range` | 1.61 ✅ |
| `volume_pca_pc1` | 1.58 ✅ |
| `sequence_patterns_agg_mean` | 1.56 ✅ |
| `sequence_patterns_agg_range` | 1.54 ✅ |
| `macd_extended_agg_range` | 1.49 ✅ |
| `time_agg_min` | 1.23 ✅ |

## Decision

**MODEL_LAB** — final=22, top_perm=0.02084, top_mi=0.0925, max_vif=7.32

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

![joint_microstructure_agg_max](plots/joint_microstructure_agg_max.png)

![joint_sequence_patterns_agg_mean](plots/joint_sequence_patterns_agg_mean.png)

![joint_time_agg_range](plots/joint_time_agg_range.png)
