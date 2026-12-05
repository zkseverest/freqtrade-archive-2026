# Feature Lab: mp_20260523_115604_SUI_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `SUI/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **63**
- After MI top-N: **63**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume_pca_pc1` | 0.01225 | 0.0757 |
| 2 | `time_agg_range` | 0.01144 | 0.0456 |
| 3 | `microstructure_agg_range` | 0.01008 | 0.0084 |
| 4 | `sequence_patterns_agg_min` | 0.00953 | 0.0246 |
| 5 | `momentum_agg_max` | 0.00744 | 0.0748 |
| 6 | `sequence_patterns_agg_mean` | 0.00638 | 0.0000 |
| 7 | `returns_pca_pc1` | 0.00358 | 0.0401 |
| 8 | `microstructure_agg_max` | 0.00340 | 0.0000 |
| 9 | `returns_agg_min` | 0.00321 | 0.0145 |
| 10 | `returns_agg_max` | 0.00273 | 0.0151 |
| 11 | `multi_timeframe_pca_pc1` | 0.00235 | 0.0000 |
| 12 | `multi_timeframe_agg_std` | 0.00216 | 0.0278 |
| 13 | `volatility_pca_pc1` | 0.00204 | 0.0000 |
| 14 | `sequence_patterns_pca_pc2` | 0.00131 | 0.0000 |
| 15 | `sequence_patterns_agg_range` | 0.00119 | 0.0398 |
| 16 | `volume_agg_max` | 0.00089 | 0.0000 |
| 17 | `regime_agg_mean` | 0.00081 | 0.0322 |
| 18 | `multi_timeframe_agg_min` | 0.00073 | 0.0106 |
| 19 | `macd_extended_pca_pc1` | 0.00060 | 0.0000 |
| 20 | `volume_agg_min` | 0.00007 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns_pca_pc1` | 7.73 ⚠️ |
| `returns_agg_min` | 5.70 ⚠️ |
| `returns_agg_max` | 4.97 ✅ |
| `multi_timeframe_pca_pc1` | 4.65 ✅ |
| `microstructure_agg_max` | 3.75 ✅ |
| `momentum_agg_max` | 3.62 ✅ |
| `multi_timeframe_agg_std` | 3.12 ✅ |
| `volume_agg_max` | 2.90 ✅ |
| `multi_timeframe_agg_min` | 2.87 ✅ |
| `microstructure_agg_range` | 2.80 ✅ |
| `sequence_patterns_agg_min` | 2.26 ✅ |
| `regime_agg_mean` | 2.03 ✅ |
| `volatility_pca_pc1` | 1.79 ✅ |
| `macd_extended_pca_pc1` | 1.66 ✅ |
| `sequence_patterns_agg_range` | 1.55 ✅ |
| `volume_pca_pc1` | 1.47 ✅ |
| `sequence_patterns_agg_mean` | 1.40 ✅ |
| `sequence_patterns_pca_pc2` | 1.29 ✅ |
| `volume_agg_min` | 1.25 ✅ |
| `time_agg_range` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.01225, top_mi=0.0757, max_vif=7.73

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

![joint_time_agg_range](plots/joint_time_agg_range.png)

![joint_volume_pca_pc1](plots/joint_volume_pca_pc1.png)
