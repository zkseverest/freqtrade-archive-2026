# Feature Lab: mp_20260523_115604_XMR_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `XMR/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **62**
- After MI top-N: **62**
- After permutation importance: **17**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `macd_extended_pca_pc2` | 0.02464 | 0.0000 |
| 2 | `returns_agg_range` | 0.01359 | 0.0209 |
| 3 | `time_pca_pc2` | 0.01156 | 0.0140 |
| 4 | `microstructure_agg_max` | 0.00985 | 0.0080 |
| 5 | `trend_agg_min` | 0.00685 | 0.0936 |
| 6 | `returns_agg_std` | 0.00589 | 0.0000 |
| 7 | `time_agg_min` | 0.00575 | 0.0178 |
| 8 | `sequence_patterns_pca_pc1` | 0.00423 | 0.0782 |
| 9 | `ichimoku_agg_max` | 0.00355 | 0.1031 |
| 10 | `sequence_patterns_pca_pc2` | 0.00323 | 0.0000 |
| 11 | `microstructure_agg_range` | 0.00232 | 0.0400 |
| 12 | `returns_pca_pc1` | 0.00221 | 0.0000 |
| 13 | `multi_timeframe_pca_pc1` | 0.00207 | 0.0000 |
| 14 | `multi_timeframe_agg_min` | 0.00152 | 0.0239 |
| 15 | `volume_pca_pc2` | 0.00150 | 0.0338 |
| 16 | `ichimoku_pca_pc2` | 0.00069 | 0.0000 |
| 17 | `multi_timeframe_pca_pc2` | 0.00001 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns_pca_pc1` | 6.66 ⚠️ |
| `returns_agg_range` | 6.08 ⚠️ |
| `returns_agg_std` | 5.85 ⚠️ |
| `volume_pca_pc2` | 4.88 ✅ |
| `multi_timeframe_pca_pc1` | 4.37 ✅ |
| `trend_agg_min` | 3.97 ✅ |
| `sequence_patterns_pca_pc1` | 3.46 ✅ |
| `multi_timeframe_agg_min` | 2.69 ✅ |
| `multi_timeframe_pca_pc2` | 2.66 ✅ |
| `macd_extended_pca_pc2` | 2.33 ✅ |
| `sequence_patterns_pca_pc2` | 2.33 ✅ |
| `ichimoku_agg_max` | 2.14 ✅ |
| `ichimoku_pca_pc2` | 1.95 ✅ |
| `microstructure_agg_max` | 1.90 ✅ |
| `microstructure_agg_range` | 1.66 ✅ |
| `time_pca_pc2` | 1.17 ✅ |
| `time_agg_min` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=17, top_perm=0.02464, top_mi=0.1031, max_vif=6.66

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

![joint_macd_extended_pca_pc2](plots/joint_macd_extended_pca_pc2.png)

![joint_returns_agg_range](plots/joint_returns_agg_range.png)

![joint_time_pca_pc2](plots/joint_time_pca_pc2.png)
