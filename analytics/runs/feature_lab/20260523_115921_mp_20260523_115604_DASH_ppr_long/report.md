# Feature Lab: mp_20260523_115604_DASH_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `DASH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **67**
- After MI top-N: **67**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `swing_position_agg_range` | 0.01561 | 0.0284 |
| 2 | `volatility_agg_std` | 0.00937 | 0.0000 |
| 3 | `sequence_patterns_agg_range` | 0.00863 | 0.0330 |
| 4 | `swing_position_pca_pc2` | 0.00756 | 0.0000 |
| 5 | `macd_extended_agg_range` | 0.00594 | 0.0025 |
| 6 | `microstructure_agg_max` | 0.00527 | 0.0037 |
| 7 | `swing_position_agg_min` | 0.00508 | 0.0000 |
| 8 | `trend_pca_pc2` | 0.00508 | 0.0857 |
| 9 | `volume_pca_pc1` | 0.00447 | 0.0104 |
| 10 | `macd_extended_agg_min` | 0.00429 | 0.0000 |
| 11 | `macd_extended_pca_pc1` | 0.00394 | 0.0000 |
| 12 | `sequence_patterns_pca_pc2` | 0.00363 | 0.0145 |
| 13 | `volatility_agg_min` | 0.00361 | 0.0252 |
| 14 | `ichimoku_pca_pc2` | 0.00279 | 0.0000 |
| 15 | `volume_agg_range` | 0.00195 | 0.0010 |
| 16 | `regime_pca_pc1` | 0.00171 | 0.0220 |
| 17 | `momentum_agg_max` | 0.00160 | 0.0618 |
| 18 | `volume_pca_pc2` | 0.00130 | 0.0000 |
| 19 | `macd_extended_pca_pc2` | 0.00120 | 0.0191 |
| 20 | `microstructure_agg_min` | 0.00090 | 0.0000 |
| 21 | `time_agg_min` | 0.00072 | 0.0220 |
| 22 | `multi_timeframe_agg_std` | 0.00059 | 0.0000 |
| 23 | `trend_agg_min` | 0.00055 | 0.0000 |
| 24 | `returns_pca_pc2` | 0.00040 | 0.0151 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `macd_extended_pca_pc2` | 6.17 ⚠️ |
| `macd_extended_agg_min` | 5.67 ⚠️ |
| `swing_position_agg_min` | 5.03 ⚠️ |
| `swing_position_pca_pc2` | 4.96 ✅ |
| `volume_pca_pc2` | 4.75 ✅ |
| `volatility_agg_std` | 4.64 ✅ |
| `momentum_agg_max` | 4.60 ✅ |
| `multi_timeframe_agg_std` | 4.48 ✅ |
| `regime_pca_pc1` | 4.34 ✅ |
| `trend_agg_min` | 3.21 ✅ |
| `trend_pca_pc2` | 2.85 ✅ |
| `microstructure_agg_max` | 2.57 ✅ |
| `volume_agg_range` | 2.57 ✅ |
| `ichimoku_pca_pc2` | 2.26 ✅ |
| `swing_position_agg_range` | 2.08 ✅ |
| `microstructure_agg_min` | 2.08 ✅ |
| `returns_pca_pc2` | 2.04 ✅ |
| `macd_extended_agg_range` | 1.94 ✅ |
| `macd_extended_pca_pc1` | 1.88 ✅ |
| `sequence_patterns_pca_pc2` | 1.72 ✅ |
| `volatility_agg_min` | 1.64 ✅ |
| `volume_pca_pc1` | 1.35 ✅ |
| `sequence_patterns_agg_range` | 1.30 ✅ |
| `time_agg_min` | 1.27 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.01561, top_mi=0.0857, max_vif=6.17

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

![joint_sequence_patterns_agg_range](plots/joint_sequence_patterns_agg_range.png)

![joint_swing_position_agg_range](plots/joint_swing_position_agg_range.png)

![joint_volatility_agg_std](plots/joint_volatility_agg_std.png)
