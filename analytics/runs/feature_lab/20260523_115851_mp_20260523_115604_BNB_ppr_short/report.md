# Feature Lab: mp_20260523_115604_BNB_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `BNB/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **64**
- After MI top-N: **64**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time_pca_pc1` | 0.01360 | 0.0000 |
| 2 | `macd_extended_agg_range` | 0.01352 | 0.0259 |
| 3 | `volatility_pca_pc1` | 0.00770 | 0.0000 |
| 4 | `momentum_agg_max` | 0.00728 | 0.0072 |
| 5 | `sequence_patterns_agg_mean` | 0.00645 | 0.0000 |
| 6 | `returns_agg_min` | 0.00627 | 0.0268 |
| 7 | `volume_pca_pc2` | 0.00618 | 0.0214 |
| 8 | `regime_agg_max` | 0.00492 | 0.0137 |
| 9 | `swing_position_agg_min` | 0.00399 | 0.0000 |
| 10 | `volatility_agg_mean` | 0.00390 | 0.0000 |
| 11 | `ichimoku_pca_pc1` | 0.00329 | 0.0000 |
| 12 | `sequence_patterns_agg_min` | 0.00186 | 0.0000 |
| 13 | `time_agg_range` | 0.00163 | 0.0000 |
| 14 | `ichimoku_agg_range` | 0.00153 | 0.0000 |
| 15 | `ichimoku_pca_pc2` | 0.00108 | 0.0000 |
| 16 | `volume_agg_max` | 0.00094 | 0.0000 |
| 17 | `trend_agg_mean` | 0.00087 | 0.0190 |
| 18 | `swing_position_agg_range` | 0.00038 | 0.0000 |
| 19 | `microstructure_agg_mean` | 0.00007 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility_agg_mean` | 6.64 ⚠️ |
| `volume_pca_pc2` | 6.20 ⚠️ |
| `returns_agg_min` | 5.15 ⚠️ |
| `ichimoku_pca_pc1` | 4.66 ✅ |
| `momentum_agg_max` | 4.46 ✅ |
| `trend_agg_mean` | 4.17 ✅ |
| `volatility_pca_pc1` | 3.04 ✅ |
| `swing_position_agg_min` | 3.03 ✅ |
| `microstructure_agg_mean` | 2.65 ✅ |
| `sequence_patterns_agg_min` | 1.97 ✅ |
| `macd_extended_agg_range` | 1.89 ✅ |
| `ichimoku_agg_range` | 1.87 ✅ |
| `regime_agg_max` | 1.68 ✅ |
| `ichimoku_pca_pc2` | 1.62 ✅ |
| `swing_position_agg_range` | 1.62 ✅ |
| `time_agg_range` | 1.43 ✅ |
| `time_pca_pc1` | 1.38 ✅ |
| `sequence_patterns_agg_mean` | 1.26 ✅ |
| `volume_agg_max` | 1.23 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.01360, top_mi=0.0268, max_vif=6.64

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

![joint_macd_extended_agg_range](plots/joint_macd_extended_agg_range.png)

![joint_time_pca_pc1](plots/joint_time_pca_pc1.png)

![joint_volatility_pca_pc1](plots/joint_volatility_pca_pc1.png)
