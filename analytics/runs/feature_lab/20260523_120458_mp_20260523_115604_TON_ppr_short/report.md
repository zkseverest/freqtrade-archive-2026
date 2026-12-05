# Feature Lab: mp_20260523_115604_TON_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `TON/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **62**
- After MI top-N: **62**
- After permutation importance: **23**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `microstructure_agg_range` | 0.04317 | 0.0374 |
| 2 | `time_pca_pc2` | 0.02004 | 0.0105 |
| 3 | `momentum_agg_range` | 0.01913 | 0.0029 |
| 4 | `microstructure_pca_pc1` | 0.01012 | 0.0348 |
| 5 | `ichimoku_agg_range` | 0.00931 | 0.0000 |
| 6 | `volatility_agg_min` | 0.00595 | 0.0065 |
| 7 | `multi_timeframe_pca_pc1` | 0.00567 | 0.0064 |
| 8 | `regime_agg_max` | 0.00528 | 0.0000 |
| 9 | `sequence_patterns_agg_range` | 0.00495 | 0.0561 |
| 10 | `swing_position_pca_pc1` | 0.00450 | 0.0250 |
| 11 | `macd_extended_pca_pc2` | 0.00376 | 0.0000 |
| 12 | `time_agg_min` | 0.00233 | 0.0345 |
| 13 | `microstructure_agg_mean` | 0.00211 | 0.0000 |
| 14 | `volume_pca_pc2` | 0.00192 | 0.0756 |
| 15 | `trend_agg_min` | 0.00151 | 0.0000 |
| 16 | `volatility_pca_pc1` | 0.00139 | 0.0545 |
| 17 | `volatility_pca_pc2` | 0.00102 | 0.0168 |
| 18 | `volume_agg_max` | 0.00097 | 0.0092 |
| 19 | `macd_extended_agg_range` | 0.00051 | 0.0000 |
| 20 | `sequence_patterns_agg_mean` | 0.00041 | 0.0025 |
| 21 | `ichimoku_agg_max` | 0.00036 | 0.0000 |
| 22 | `sequence_patterns_agg_std` | 0.00020 | 0.0000 |
| 23 | `multi_timeframe_agg_min` | 0.00006 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility_pca_pc2` | 7.99 ⚠️ |
| `microstructure_pca_pc1` | 7.09 ⚠️ |
| `swing_position_pca_pc1` | 6.87 ⚠️ |
| `ichimoku_agg_range` | 5.81 ⚠️ |
| `microstructure_agg_mean` | 5.06 ⚠️ |
| `multi_timeframe_pca_pc1` | 4.98 ✅ |
| `ichimoku_agg_max` | 4.69 ✅ |
| `volume_pca_pc2` | 3.64 ✅ |
| `volatility_pca_pc1` | 3.43 ✅ |
| `sequence_patterns_agg_std` | 3.36 ✅ |
| `sequence_patterns_agg_range` | 2.98 ✅ |
| `microstructure_agg_range` | 2.88 ✅ |
| `multi_timeframe_agg_min` | 2.76 ✅ |
| `momentum_agg_range` | 2.62 ✅ |
| `regime_agg_max` | 2.34 ✅ |
| `trend_agg_min` | 2.05 ✅ |
| `macd_extended_pca_pc2` | 2.04 ✅ |
| `volatility_agg_min` | 1.64 ✅ |
| `macd_extended_agg_range` | 1.41 ✅ |
| `volume_agg_max` | 1.28 ✅ |
| `sequence_patterns_agg_mean` | 1.27 ✅ |
| `time_pca_pc2` | 1.24 ✅ |
| `time_agg_min` | 1.16 ✅ |

## Decision

**MODEL_LAB** — final=23, top_perm=0.04317, top_mi=0.0756, max_vif=7.99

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

![joint_microstructure_agg_range](plots/joint_microstructure_agg_range.png)

![joint_momentum_agg_range](plots/joint_momentum_agg_range.png)

![joint_time_pca_pc2](plots/joint_time_pca_pc2.png)
