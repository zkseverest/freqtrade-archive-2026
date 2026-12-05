# Feature Lab: mp_20260523_115604_TRX_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `TRX/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **65**
- After MI top-N: **65**
- After permutation importance: **21**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `regime_agg_mean` | 0.01232 | 0.0298 |
| 2 | `volume_agg_min` | 0.01128 | 0.0000 |
| 3 | `volatility_agg_min` | 0.00916 | 0.0183 |
| 4 | `regime_agg_min` | 0.00877 | 0.0000 |
| 5 | `volume_agg_max` | 0.00711 | 0.0452 |
| 6 | `sequence_patterns_pca_pc2` | 0.00583 | 0.0000 |
| 7 | `multi_timeframe_pca_pc1` | 0.00568 | 0.0284 |
| 8 | `returns_pca_pc2` | 0.00513 | 0.0000 |
| 9 | `swing_position_agg_range` | 0.00500 | 0.0230 |
| 10 | `time_agg_min` | 0.00468 | 0.0405 |
| 11 | `macd_extended_pca_pc2` | 0.00445 | 0.0000 |
| 12 | `microstructure_pca_pc2` | 0.00320 | 0.0000 |
| 13 | `sequence_patterns_pca_pc1` | 0.00274 | 0.0000 |
| 14 | `trend_agg_min` | 0.00232 | 0.0262 |
| 15 | `volume_pca_pc2` | 0.00206 | 0.0000 |
| 16 | `microstructure_agg_mean` | 0.00205 | 0.0000 |
| 17 | `volatility_agg_range` | 0.00197 | 0.0000 |
| 18 | `returns_agg_max` | 0.00171 | 0.0000 |
| 19 | `macd_extended_agg_min` | 0.00110 | 0.0000 |
| 20 | `multi_timeframe_pca_pc2` | 0.00072 | 0.0308 |
| 21 | `momentum_agg_max` | 0.00041 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `microstructure_pca_pc2` | 8.09 ⚠️ |
| `microstructure_agg_mean` | 6.57 ⚠️ |
| `volume_pca_pc2` | 6.07 ⚠️ |
| `returns_agg_max` | 5.92 ⚠️ |
| `momentum_agg_max` | 5.86 ⚠️ |
| `sequence_patterns_pca_pc1` | 4.45 ✅ |
| `macd_extended_agg_min` | 3.73 ✅ |
| `macd_extended_pca_pc2` | 3.21 ✅ |
| `multi_timeframe_pca_pc1` | 2.85 ✅ |
| `trend_agg_min` | 2.67 ✅ |
| `sequence_patterns_pca_pc2` | 2.37 ✅ |
| `volatility_agg_range` | 1.98 ✅ |
| `returns_pca_pc2` | 1.88 ✅ |
| `volume_agg_max` | 1.86 ✅ |
| `multi_timeframe_pca_pc2` | 1.78 ✅ |
| `swing_position_agg_range` | 1.57 ✅ |
| `regime_agg_mean` | 1.47 ✅ |
| `regime_agg_min` | 1.40 ✅ |
| `volume_agg_min` | 1.34 ✅ |
| `volatility_agg_min` | 1.17 ✅ |
| `time_agg_min` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=21, top_perm=0.01232, top_mi=0.0452, max_vif=8.09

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

![joint_regime_agg_mean](plots/joint_regime_agg_mean.png)

![joint_volatility_agg_min](plots/joint_volatility_agg_min.png)

![joint_volume_agg_min](plots/joint_volume_agg_min.png)
