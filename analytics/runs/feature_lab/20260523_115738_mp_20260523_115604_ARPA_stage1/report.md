# Feature Lab: mp_20260523_115604_ARPA_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ARPA/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **64**
- After MI top-N: **64**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `swing_position_agg_min` | 0.01272 | 0.0328 |
| 2 | `multi_timeframe_agg_min` | 0.00664 | 0.1197 |
| 3 | `multi_timeframe_pca_pc1` | 0.00338 | 0.1145 |
| 4 | `returns_agg_min` | 0.00306 | 0.0043 |
| 5 | `ichimoku_agg_range` | 0.00226 | 0.0124 |
| 6 | `sequence_patterns_pca_pc2` | 0.00188 | 0.0000 |
| 7 | `regime_pca_pc2` | 0.00187 | 0.0194 |
| 8 | `trend_agg_min` | 0.00185 | 0.0095 |
| 9 | `multi_timeframe_agg_std` | 0.00173 | 0.2712 |
| 10 | `regime_agg_mean` | 0.00120 | 0.0097 |
| 11 | `volume_pca_pc1` | 0.00109 | 0.0033 |
| 12 | `microstructure_pca_pc2` | 0.00093 | 0.0049 |
| 13 | `sequence_patterns_agg_mean` | 0.00089 | 0.0071 |
| 14 | `returns_agg_std` | 0.00077 | 0.0050 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns_agg_min` | 4.56 ✅ |
| `multi_timeframe_pca_pc1` | 3.84 ✅ |
| `multi_timeframe_agg_std` | 2.80 ✅ |
| `regime_pca_pc2` | 2.74 ✅ |
| `returns_agg_std` | 2.73 ✅ |
| `swing_position_agg_min` | 2.70 ✅ |
| `multi_timeframe_agg_min` | 2.48 ✅ |
| `trend_agg_min` | 1.86 ✅ |
| `microstructure_pca_pc2` | 1.61 ✅ |
| `sequence_patterns_pca_pc2` | 1.48 ✅ |
| `volume_pca_pc1` | 1.38 ✅ |
| `regime_agg_mean` | 1.31 ✅ |
| `sequence_patterns_agg_mean` | 1.25 ✅ |
| `ichimoku_agg_range` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01272, top_mi=0.2712, max_vif=4.56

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

![joint_multi_timeframe_agg_min](plots/joint_multi_timeframe_agg_min.png)

![joint_multi_timeframe_pca_pc1](plots/joint_multi_timeframe_pca_pc1.png)

![joint_swing_position_agg_min](plots/joint_swing_position_agg_min.png)
