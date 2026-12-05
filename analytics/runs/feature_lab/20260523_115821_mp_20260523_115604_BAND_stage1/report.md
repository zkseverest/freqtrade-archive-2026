# Feature Lab: mp_20260523_115604_BAND_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `BAND/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **66**
- After MI top-N: **66**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `regime_pca_pc1` | 0.01431 | 0.0154 |
| 2 | `volume_pca_pc2` | 0.01075 | 0.0055 |
| 3 | `multi_timeframe_pca_pc2` | 0.00935 | 0.0270 |
| 4 | `macd_extended_agg_range` | 0.00806 | 0.0051 |
| 5 | `swing_position_agg_range` | 0.00770 | 0.0069 |
| 6 | `momentum_agg_max` | 0.00638 | 0.0096 |
| 7 | `multi_timeframe_pca_pc1` | 0.00628 | 0.0591 |
| 8 | `volume_agg_range` | 0.00388 | 0.0269 |
| 9 | `ichimoku_agg_max` | 0.00365 | 0.0007 |
| 10 | `swing_position_pca_pc1` | 0.00270 | 0.0226 |
| 11 | `sequence_patterns_pca_pc2` | 0.00251 | 0.0049 |
| 12 | `ichimoku_agg_range` | 0.00231 | 0.0023 |
| 13 | `macd_extended_pca_pc2` | 0.00195 | 0.0000 |
| 14 | `time_agg_min` | 0.00110 | 0.0174 |
| 15 | `microstructure_agg_range` | 0.00108 | 0.0082 |
| 16 | `returns_agg_range` | 0.00078 | 0.0199 |
| 17 | `regime_agg_max` | 0.00069 | 0.0054 |
| 18 | `multi_timeframe_agg_min` | 0.00037 | 0.1058 |
| 19 | `microstructure_agg_mean` | 0.00032 | 0.0118 |
| 20 | `volume_agg_min` | 0.00015 | 0.0275 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `swing_position_pca_pc1` | 9.76 ⚠️ |
| `ichimoku_agg_max` | 6.23 ⚠️ |
| `multi_timeframe_pca_pc1` | 5.92 ⚠️ |
| `volume_pca_pc2` | 5.28 ⚠️ |
| `momentum_agg_max` | 5.25 ⚠️ |
| `macd_extended_pca_pc2` | 4.71 ✅ |
| `regime_pca_pc1` | 4.39 ✅ |
| `volume_agg_range` | 4.00 ✅ |
| `ichimoku_agg_range` | 3.73 ✅ |
| `volume_agg_min` | 3.39 ✅ |
| `multi_timeframe_agg_min` | 3.27 ✅ |
| `multi_timeframe_pca_pc2` | 2.52 ✅ |
| `regime_agg_max` | 2.38 ✅ |
| `microstructure_agg_range` | 2.16 ✅ |
| `swing_position_agg_range` | 1.88 ✅ |
| `sequence_patterns_pca_pc2` | 1.76 ✅ |
| `macd_extended_agg_range` | 1.54 ✅ |
| `microstructure_agg_mean` | 1.43 ✅ |
| `returns_agg_range` | 1.38 ✅ |
| `time_agg_min` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.01431, top_mi=0.1058, max_vif=9.76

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

![joint_regime_pca_pc1](plots/joint_regime_pca_pc1.png)

![joint_volume_pca_pc2](plots/joint_volume_pca_pc2.png)
