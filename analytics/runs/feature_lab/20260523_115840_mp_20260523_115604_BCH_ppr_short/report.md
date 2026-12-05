# Feature Lab: mp_20260523_115604_BCH_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `BCH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **65**
- After MI top-N: **65**
- After permutation importance: **25**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `sequence_patterns_pca_pc1` | 0.03669 | 0.0768 |
| 2 | `sequence_patterns_agg_mean` | 0.01836 | 0.0000 |
| 3 | `microstructure_agg_range` | 0.01485 | 0.0000 |
| 4 | `momentum_agg_range` | 0.01431 | 0.0600 |
| 5 | `ichimoku_pca_pc2` | 0.01299 | 0.0685 |
| 6 | `swing_position_agg_range` | 0.01272 | 0.0090 |
| 7 | `returns_pca_pc2` | 0.01031 | 0.0201 |
| 8 | `regime_agg_max` | 0.00742 | 0.0000 |
| 9 | `ichimoku_agg_range` | 0.00719 | 0.0000 |
| 10 | `macd_extended_pca_pc2` | 0.00657 | 0.0721 |
| 11 | `sequence_patterns_pca_pc2` | 0.00629 | 0.0000 |
| 12 | `volume_pca_pc2` | 0.00590 | 0.0398 |
| 13 | `macd_extended_agg_range` | 0.00571 | 0.0179 |
| 14 | `volume_pca_pc1` | 0.00438 | 0.0000 |
| 15 | `swing_position_agg_min` | 0.00272 | 0.0155 |
| 16 | `macd_extended_agg_min` | 0.00259 | 0.0202 |
| 17 | `regime_agg_min` | 0.00259 | 0.0000 |
| 18 | `multi_timeframe_pca_pc2` | 0.00239 | 0.0156 |
| 19 | `returns_agg_max` | 0.00205 | 0.0000 |
| 20 | `microstructure_agg_mean` | 0.00193 | 0.0843 |
| 21 | `sequence_patterns_agg_min` | 0.00133 | 0.0342 |
| 22 | `volatility_agg_std` | 0.00128 | 0.0000 |
| 23 | `momentum_agg_max` | 0.00064 | 0.0149 |
| 24 | `trend_agg_mean` | 0.00033 | 0.0079 |
| 25 | `swing_position_agg_mean` | 0.00030 | 0.1177 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `macd_extended_pca_pc2` | 8.73 ⚠️ |
| `sequence_patterns_pca_pc1` | 8.09 ⚠️ |
| `returns_agg_max` | 7.70 ⚠️ |
| `volume_pca_pc2` | 5.74 ⚠️ |
| `swing_position_agg_mean` | 5.60 ⚠️ |
| `sequence_patterns_agg_min` | 5.35 ⚠️ |
| `momentum_agg_max` | 4.41 ✅ |
| `momentum_agg_range` | 4.35 ✅ |
| `swing_position_agg_range` | 3.93 ✅ |
| `volatility_agg_std` | 3.89 ✅ |
| `regime_agg_max` | 3.62 ✅ |
| `macd_extended_agg_min` | 3.58 ✅ |
| `swing_position_agg_min` | 3.38 ✅ |
| `trend_agg_mean` | 3.12 ✅ |
| `microstructure_agg_mean` | 3.06 ✅ |
| `ichimoku_agg_range` | 2.62 ✅ |
| `volume_pca_pc1` | 2.32 ✅ |
| `multi_timeframe_pca_pc2` | 2.28 ✅ |
| `macd_extended_agg_range` | 2.10 ✅ |
| `ichimoku_pca_pc2` | 1.84 ✅ |
| `returns_pca_pc2` | 1.81 ✅ |
| `sequence_patterns_agg_mean` | 1.57 ✅ |
| `sequence_patterns_pca_pc2` | 1.54 ✅ |
| `regime_agg_min` | 1.47 ✅ |
| `microstructure_agg_range` | 1.40 ✅ |

## Decision

**MODEL_LAB** — final=25, top_perm=0.03669, top_mi=0.1177, max_vif=8.73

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

![joint_sequence_patterns_agg_mean](plots/joint_sequence_patterns_agg_mean.png)

![joint_sequence_patterns_pca_pc1](plots/joint_sequence_patterns_pca_pc1.png)
