# Feature Lab: mp_20260523_115604_SUI_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `SUI/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **64**
- After MI top-N: **64**
- After permutation importance: **26**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `multi_timeframe_pca_pc2` | 0.02095 | 0.0242 |
| 2 | `swing_position_agg_mean` | 0.01225 | 0.0152 |
| 3 | `volatility_agg_std` | 0.00693 | 0.0177 |
| 4 | `time_agg_range` | 0.00639 | 0.0206 |
| 5 | `regime_agg_min` | 0.00586 | 0.0259 |
| 6 | `volume_agg_max` | 0.00409 | 0.0107 |
| 7 | `regime_pca_pc2` | 0.00404 | 0.0155 |
| 8 | `time_agg_min` | 0.00371 | 0.0161 |
| 9 | `swing_position_pca_pc2` | 0.00211 | 0.0141 |
| 10 | `regime_agg_mean` | 0.00196 | 0.0061 |
| 11 | `time_pca_pc1` | 0.00163 | 0.0226 |
| 12 | `macd_extended_agg_min` | 0.00154 | 0.0078 |
| 13 | `volatility_pca_pc1` | 0.00133 | 0.0093 |
| 14 | `returns_pca_pc1` | 0.00117 | 0.0077 |
| 15 | `multi_timeframe_agg_std` | 0.00114 | 0.3076 |
| 16 | `macd_extended_pca_pc2` | 0.00113 | 0.0098 |
| 17 | `volume_pca_pc2` | 0.00080 | 0.0051 |
| 18 | `volume_agg_min` | 0.00066 | 0.0626 |
| 19 | `sequence_patterns_agg_mean` | 0.00062 | 0.0000 |
| 20 | `sequence_patterns_agg_min` | 0.00055 | 0.0000 |
| 21 | `microstructure_pca_pc2` | 0.00041 | 0.0009 |
| 22 | `momentum_agg_max` | 0.00034 | 0.0086 |
| 23 | `swing_position_agg_min` | 0.00023 | 0.0117 |
| 24 | `sequence_patterns_agg_std` | 0.00019 | 0.0158 |
| 25 | `returns_pca_pc2` | 0.00019 | 0.0000 |
| 26 | `returns_agg_std` | 0.00011 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility_agg_std` | 8.71 ⚠️ |
| `volume_pca_pc2` | 6.70 ⚠️ |
| `returns_pca_pc1` | 6.34 ⚠️ |
| `macd_extended_pca_pc2` | 5.97 ⚠️ |
| `macd_extended_agg_min` | 5.49 ⚠️ |
| `volatility_pca_pc1` | 4.92 ✅ |
| `volume_agg_max` | 4.76 ✅ |
| `regime_pca_pc2` | 4.55 ✅ |
| `momentum_agg_max` | 4.54 ✅ |
| `swing_position_agg_min` | 3.96 ✅ |
| `multi_timeframe_agg_std` | 3.31 ✅ |
| `swing_position_pca_pc2` | 3.01 ✅ |
| `multi_timeframe_pca_pc2` | 2.68 ✅ |
| `sequence_patterns_agg_min` | 2.65 ✅ |
| `returns_agg_std` | 2.46 ✅ |
| `regime_agg_mean` | 2.23 ✅ |
| `microstructure_pca_pc2` | 2.07 ✅ |
| `sequence_patterns_agg_std` | 1.87 ✅ |
| `swing_position_agg_mean` | 1.75 ✅ |
| `returns_pca_pc2` | 1.66 ✅ |
| `sequence_patterns_agg_mean` | 1.61 ✅ |
| `regime_agg_min` | 1.48 ✅ |
| `volume_agg_min` | 1.43 ✅ |
| `time_pca_pc1` | 1.41 ✅ |
| `time_agg_range` | 1.37 ✅ |
| `time_agg_min` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=26, top_perm=0.02095, top_mi=0.3076, max_vif=8.71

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

![joint_multi_timeframe_pca_pc2](plots/joint_multi_timeframe_pca_pc2.png)

![joint_swing_position_agg_mean](plots/joint_swing_position_agg_mean.png)

![joint_volatility_agg_std](plots/joint_volatility_agg_std.png)
