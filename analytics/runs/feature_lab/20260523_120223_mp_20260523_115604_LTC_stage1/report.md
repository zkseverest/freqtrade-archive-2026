# Feature Lab: mp_20260523_115604_LTC_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `LTC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **67**
- After MI top-N: **67**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume_agg_min` | 0.02340 | 0.0431 |
| 2 | `swing_position_pca_pc2` | 0.01515 | 0.0074 |
| 3 | `multi_timeframe_pca_pc1` | 0.00934 | 0.0728 |
| 4 | `volume_pca_pc2` | 0.00582 | 0.0098 |
| 5 | `multi_timeframe_pca_pc2` | 0.00517 | 0.0143 |
| 6 | `volatility_agg_std` | 0.00335 | 0.0106 |
| 7 | `multi_timeframe_agg_min` | 0.00304 | 0.1508 |
| 8 | `volatility_pca_pc1` | 0.00223 | 0.0189 |
| 9 | `microstructure_pca_pc2` | 0.00212 | 0.0000 |
| 10 | `macd_extended_pca_pc2` | 0.00164 | 0.0104 |
| 11 | `multi_timeframe_agg_std` | 0.00160 | 0.2864 |
| 12 | `regime_agg_min` | 0.00135 | 0.0229 |
| 13 | `trend_agg_range` | 0.00127 | 0.0097 |
| 14 | `sequence_patterns_pca_pc2` | 0.00036 | 0.0000 |
| 15 | `returns_pca_pc2` | 0.00029 | 0.0050 |
| 16 | `returns_agg_range` | 0.00026 | 0.0081 |
| 17 | `regime_pca_pc2` | 0.00012 | 0.0063 |
| 18 | `momentum_agg_max` | 0.00010 | 0.0049 |
| 19 | `returns_agg_min` | 0.00000 | 0.0179 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility_pca_pc1` | 7.68 ⚠️ |
| `multi_timeframe_pca_pc1` | 7.28 ⚠️ |
| `returns_agg_min` | 7.13 ⚠️ |
| `volatility_agg_std` | 5.63 ⚠️ |
| `regime_pca_pc2` | 5.22 ⚠️ |
| `volume_pca_pc2` | 4.66 ✅ |
| `multi_timeframe_agg_std` | 4.46 ✅ |
| `multi_timeframe_pca_pc2` | 4.22 ✅ |
| `momentum_agg_max` | 3.69 ✅ |
| `swing_position_pca_pc2` | 3.66 ✅ |
| `returns_agg_range` | 3.07 ✅ |
| `multi_timeframe_agg_min` | 2.79 ✅ |
| `macd_extended_pca_pc2` | 2.45 ✅ |
| `microstructure_pca_pc2` | 2.26 ✅ |
| `sequence_patterns_pca_pc2` | 2.06 ✅ |
| `trend_agg_range` | 2.01 ✅ |
| `regime_agg_min` | 1.57 ✅ |
| `returns_pca_pc2` | 1.48 ✅ |
| `volume_agg_min` | 1.39 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.02340, top_mi=0.2864, max_vif=7.68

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

![joint_multi_timeframe_pca_pc1](plots/joint_multi_timeframe_pca_pc1.png)

![joint_swing_position_pca_pc2](plots/joint_swing_position_pca_pc2.png)

![joint_volume_agg_min](plots/joint_volume_agg_min.png)
