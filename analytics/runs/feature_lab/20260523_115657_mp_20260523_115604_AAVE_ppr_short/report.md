# Feature Lab: mp_20260523_115604_AAVE_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `AAVE/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **62**
- After MI top-N: **62**
- After permutation importance: **22**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ichimoku_pca_pc2` | 0.03606 | 0.0000 |
| 2 | `volume_pca_pc2` | 0.01015 | 0.0000 |
| 3 | `regime_agg_min` | 0.00822 | 0.0000 |
| 4 | `volume_agg_max` | 0.00694 | 0.0195 |
| 5 | `microstructure_agg_max` | 0.00627 | 0.0268 |
| 6 | `macd_extended_agg_min` | 0.00627 | 0.0000 |
| 7 | `volume_agg_min` | 0.00513 | 0.0551 |
| 8 | `regime_pca_pc1` | 0.00488 | 0.0581 |
| 9 | `swing_position_pca_pc2` | 0.00482 | 0.0384 |
| 10 | `returns_pca_pc1` | 0.00392 | 0.0000 |
| 11 | `ichimoku_agg_min` | 0.00377 | 0.0000 |
| 12 | `volatility_agg_min` | 0.00323 | 0.0000 |
| 13 | `multi_timeframe_pca_pc1` | 0.00309 | 0.0000 |
| 14 | `volatility_agg_range` | 0.00248 | 0.0267 |
| 15 | `sequence_patterns_pca_pc2` | 0.00226 | 0.0214 |
| 16 | `momentum_agg_min` | 0.00224 | 0.0000 |
| 17 | `multi_timeframe_agg_mean` | 0.00216 | 0.0164 |
| 18 | `sequence_patterns_agg_mean` | 0.00207 | 0.0000 |
| 19 | `time_agg_min` | 0.00195 | 0.0000 |
| 20 | `time_agg_range` | 0.00157 | 0.0195 |
| 21 | `microstructure_agg_min` | 0.00146 | 0.0000 |
| 22 | `returns_pca_pc2` | 0.00136 | 0.0206 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns_pca_pc1` | 4.55 ✅ |
| `volume_pca_pc2` | 4.54 ✅ |
| `swing_position_pca_pc2` | 3.45 ✅ |
| `multi_timeframe_pca_pc1` | 3.36 ✅ |
| `ichimoku_agg_min` | 2.95 ✅ |
| `ichimoku_pca_pc2` | 2.87 ✅ |
| `macd_extended_agg_min` | 2.67 ✅ |
| `multi_timeframe_agg_mean` | 2.64 ✅ |
| `regime_pca_pc1` | 2.59 ✅ |
| `volatility_agg_range` | 2.18 ✅ |
| `microstructure_agg_min` | 2.08 ✅ |
| `momentum_agg_min` | 1.92 ✅ |
| `microstructure_agg_max` | 1.89 ✅ |
| `returns_pca_pc2` | 1.87 ✅ |
| `sequence_patterns_pca_pc2` | 1.72 ✅ |
| `volatility_agg_min` | 1.63 ✅ |
| `volume_agg_min` | 1.54 ✅ |
| `sequence_patterns_agg_mean` | 1.37 ✅ |
| `regime_agg_min` | 1.30 ✅ |
| `time_agg_min` | 1.23 ✅ |
| `time_agg_range` | 1.10 ✅ |
| `volume_agg_max` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=22, top_perm=0.03606, top_mi=0.0581, max_vif=4.55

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

![joint_ichimoku_pca_pc2](plots/joint_ichimoku_pca_pc2.png)

![joint_regime_agg_min](plots/joint_regime_agg_min.png)

![joint_volume_pca_pc2](plots/joint_volume_pca_pc2.png)
