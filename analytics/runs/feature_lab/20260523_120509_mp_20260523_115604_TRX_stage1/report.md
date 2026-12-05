# Feature Lab: mp_20260523_115604_TRX_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `TRX/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **65**
- After MI top-N: **65**
- After permutation importance: **17**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time_agg_min` | 0.01042 | 0.0243 |
| 2 | `microstructure_pca_pc2` | 0.01030 | 0.0000 |
| 3 | `regime_pca_pc1` | 0.00902 | 0.0126 |
| 4 | `returns_agg_min` | 0.00632 | 0.0000 |
| 5 | `ichimoku_pca_pc2` | 0.00563 | 0.0246 |
| 6 | `trend_agg_max` | 0.00561 | 0.0097 |
| 7 | `volume_agg_max` | 0.00373 | 0.0218 |
| 8 | `regime_agg_min` | 0.00226 | 0.0177 |
| 9 | `volume_pca_pc2` | 0.00173 | 0.0000 |
| 10 | `multi_timeframe_agg_max` | 0.00145 | 0.4160 |
| 11 | `regime_agg_max` | 0.00101 | 0.0075 |
| 12 | `multi_timeframe_agg_std` | 0.00099 | 0.2964 |
| 13 | `returns_pca_pc2` | 0.00097 | 0.0000 |
| 14 | `sequence_patterns_agg_range` | 0.00093 | 0.0000 |
| 15 | `time_pca_pc2` | 0.00063 | 0.0004 |
| 16 | `ichimoku_agg_max` | 0.00052 | 0.0022 |
| 17 | `sequence_patterns_agg_min` | 0.00014 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `regime_pca_pc1` | 7.64 ⚠️ |
| `multi_timeframe_agg_max` | 7.13 ⚠️ |
| `multi_timeframe_agg_std` | 4.84 ✅ |
| `volume_pca_pc2` | 3.85 ✅ |
| `trend_agg_max` | 3.39 ✅ |
| `regime_agg_max` | 3.08 ✅ |
| `returns_agg_min` | 3.08 ✅ |
| `ichimoku_agg_max` | 2.18 ✅ |
| `sequence_patterns_agg_min` | 1.93 ✅ |
| `ichimoku_pca_pc2` | 1.54 ✅ |
| `regime_agg_min` | 1.46 ✅ |
| `microstructure_pca_pc2` | 1.43 ✅ |
| `sequence_patterns_agg_range` | 1.38 ✅ |
| `returns_pca_pc2` | 1.32 ✅ |
| `volume_agg_max` | 1.23 ✅ |
| `time_agg_min` | 1.07 ✅ |
| `time_pca_pc2` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=17, top_perm=0.01042, top_mi=0.4160, max_vif=7.64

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

![joint_microstructure_pca_pc2](plots/joint_microstructure_pca_pc2.png)

![joint_regime_pca_pc1](plots/joint_regime_pca_pc1.png)

![joint_time_agg_min](plots/joint_time_agg_min.png)
