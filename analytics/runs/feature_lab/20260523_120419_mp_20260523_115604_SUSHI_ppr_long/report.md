# Feature Lab: mp_20260523_115604_SUSHI_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `SUSHI/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **60**
- After MI top-N: **60**
- After permutation importance: **22**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time_agg_min` | 0.02232 | 0.0000 |
| 2 | `trend_agg_range` | 0.01941 | 0.0117 |
| 3 | `regime_pca_pc2` | 0.01187 | 0.0064 |
| 4 | `returns_pca_pc2` | 0.01174 | 0.0000 |
| 5 | `volatility_pca_pc2` | 0.00842 | 0.0000 |
| 6 | `swing_position_agg_range` | 0.00591 | 0.0000 |
| 7 | `microstructure_agg_mean` | 0.00553 | 0.0000 |
| 8 | `regime_pca_pc1` | 0.00346 | 0.0519 |
| 9 | `time_pca_pc1` | 0.00302 | 0.0000 |
| 10 | `regime_agg_max` | 0.00298 | 0.0000 |
| 11 | `ichimoku_agg_range` | 0.00297 | 0.0000 |
| 12 | `swing_position_pca_pc2` | 0.00294 | 0.0000 |
| 13 | `sequence_patterns_pca_pc1` | 0.00237 | 0.0000 |
| 14 | `multi_timeframe_agg_max` | 0.00228 | 0.0000 |
| 15 | `macd_extended_agg_min` | 0.00170 | 0.0000 |
| 16 | `volume_agg_min` | 0.00167 | 0.0677 |
| 17 | `returns_agg_std` | 0.00152 | 0.0000 |
| 18 | `ichimoku_pca_pc2` | 0.00147 | 0.0404 |
| 19 | `momentum_agg_range` | 0.00090 | 0.0000 |
| 20 | `multi_timeframe_agg_min` | 0.00056 | 0.0000 |
| 21 | `sequence_patterns_pca_pc2` | 0.00044 | 0.0238 |
| 22 | `trend_agg_min` | 0.00003 | 0.0099 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `regime_pca_pc1` | 8.59 ⚠️ |
| `multi_timeframe_agg_max` | 7.55 ⚠️ |
| `volatility_pca_pc2` | 7.03 ⚠️ |
| `macd_extended_agg_min` | 6.03 ⚠️ |
| `regime_agg_max` | 5.06 ⚠️ |
| `regime_pca_pc2` | 4.33 ✅ |
| `trend_agg_range` | 3.73 ✅ |
| `swing_position_pca_pc2` | 3.72 ✅ |
| `microstructure_agg_mean` | 3.37 ✅ |
| `sequence_patterns_pca_pc1` | 3.27 ✅ |
| `ichimoku_pca_pc2` | 3.11 ✅ |
| `trend_agg_min` | 2.67 ✅ |
| `sequence_patterns_pca_pc2` | 2.54 ✅ |
| `returns_agg_std` | 2.36 ✅ |
| `momentum_agg_range` | 2.34 ✅ |
| `multi_timeframe_agg_min` | 2.28 ✅ |
| `ichimoku_agg_range` | 1.99 ✅ |
| `returns_pca_pc2` | 1.79 ✅ |
| `swing_position_agg_range` | 1.56 ✅ |
| `volume_agg_min` | 1.28 ✅ |
| `time_agg_min` | 1.23 ✅ |
| `time_pca_pc1` | 1.17 ✅ |

## Decision

**MODEL_LAB** — final=22, top_perm=0.02232, top_mi=0.0677, max_vif=8.59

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

![joint_regime_pca_pc2](plots/joint_regime_pca_pc2.png)

![joint_time_agg_min](plots/joint_time_agg_min.png)

![joint_trend_agg_range](plots/joint_trend_agg_range.png)
