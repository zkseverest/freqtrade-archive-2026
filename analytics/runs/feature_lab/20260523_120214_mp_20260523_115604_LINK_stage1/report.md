# Feature Lab: mp_20260523_115604_LINK_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `LINK/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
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
| 1 | `macd_extended_agg_min` | 0.00634 | 0.0000 |
| 2 | `swing_position_agg_std` | 0.00455 | 0.0040 |
| 3 | `time_agg_min` | 0.00452 | 0.0193 |
| 4 | `trend_agg_min` | 0.00427 | 0.0046 |
| 5 | `volume_agg_max` | 0.00358 | 0.0033 |
| 6 | `trend_pca_pc1` | 0.00201 | 0.0145 |
| 7 | `sequence_patterns_agg_range` | 0.00196 | 0.0157 |
| 8 | `microstructure_pca_pc2` | 0.00177 | 0.0072 |
| 9 | `volume_pca_pc2` | 0.00105 | 0.0163 |
| 10 | `regime_agg_mean` | 0.00099 | 0.0060 |
| 11 | `sequence_patterns_agg_min` | 0.00089 | 0.0000 |
| 12 | `returns_pca_pc2` | 0.00084 | 0.0000 |
| 13 | `sequence_patterns_pca_pc2` | 0.00084 | 0.0142 |
| 14 | `swing_position_agg_min` | 0.00061 | 0.0000 |
| 15 | `returns_pca_pc1` | 0.00054 | 0.0025 |
| 16 | `microstructure_agg_max` | 0.00050 | 0.0000 |
| 17 | `microstructure_agg_min` | 0.00030 | 0.0018 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `trend_pca_pc1` | 8.99 ⚠️ |
| `returns_pca_pc1` | 7.66 ⚠️ |
| `volume_pca_pc2` | 4.57 ✅ |
| `swing_position_agg_min` | 3.07 ✅ |
| `macd_extended_agg_min` | 2.65 ✅ |
| `microstructure_pca_pc2` | 2.63 ✅ |
| `sequence_patterns_agg_min` | 2.16 ✅ |
| `sequence_patterns_pca_pc2` | 2.14 ✅ |
| `trend_agg_min` | 2.07 ✅ |
| `microstructure_agg_min` | 2.03 ✅ |
| `microstructure_agg_max` | 1.90 ✅ |
| `returns_pca_pc2` | 1.65 ✅ |
| `sequence_patterns_agg_range` | 1.41 ✅ |
| `regime_agg_mean` | 1.35 ✅ |
| `swing_position_agg_std` | 1.11 ✅ |
| `time_agg_min` | 1.04 ✅ |
| `volume_agg_max` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=17, top_perm=0.00634, top_mi=0.0193, max_vif=8.99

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

![joint_macd_extended_agg_min](plots/joint_macd_extended_agg_min.png)

![joint_swing_position_agg_std](plots/joint_swing_position_agg_std.png)

![joint_time_agg_min](plots/joint_time_agg_min.png)
