# Feature Lab: mp_20260523_115604_DOGE_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `DOGE/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **61**
- After MI top-N: **61**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time_agg_min` | 0.04094 | 0.0751 |
| 2 | `trend_agg_min` | 0.02474 | 0.0050 |
| 3 | `returns_agg_max` | 0.02340 | 0.0242 |
| 4 | `volume_pca_pc2` | 0.01793 | 0.0022 |
| 5 | `volume_agg_max` | 0.01572 | 0.0131 |
| 6 | `multi_timeframe_pca_pc1` | 0.01523 | 0.0799 |
| 7 | `momentum_agg_min` | 0.00844 | 0.0058 |
| 8 | `volume_pca_pc1` | 0.00808 | 0.0000 |
| 9 | `macd_extended_agg_range` | 0.00783 | 0.0014 |
| 10 | `regime_agg_max` | 0.00646 | 0.0412 |
| 11 | `microstructure_pca_pc1` | 0.00534 | 0.0000 |
| 12 | `regime_agg_min` | 0.00376 | 0.0000 |
| 13 | `regime_pca_pc2` | 0.00351 | 0.0428 |
| 14 | `macd_extended_agg_min` | 0.00331 | 0.0000 |
| 15 | `volatility_agg_min` | 0.00300 | 0.0398 |
| 16 | `returns_pca_pc1` | 0.00287 | 0.0379 |
| 17 | `volume_agg_min` | 0.00266 | 0.0383 |
| 18 | `microstructure_agg_min` | 0.00227 | 0.0000 |
| 19 | `volatility_pca_pc1` | 0.00204 | 0.0139 |
| 20 | `sequence_patterns_agg_range` | 0.00163 | 0.0000 |
| 21 | `momentum_agg_max` | 0.00048 | 0.0000 |
| 22 | `returns_agg_min` | 0.00020 | 0.0046 |
| 23 | `ichimoku_agg_range` | 0.00016 | 0.0000 |
| 24 | `multi_timeframe_agg_mean` | 0.00002 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns_pca_pc1` | 9.83 ⚠️ |
| `returns_agg_min` | 8.63 ⚠️ |
| `regime_pca_pc2` | 7.97 ⚠️ |
| `returns_agg_max` | 7.83 ⚠️ |
| `microstructure_pca_pc1` | 7.61 ⚠️ |
| `volume_pca_pc2` | 6.24 ⚠️ |
| `momentum_agg_max` | 4.02 ✅ |
| `volume_agg_max` | 3.92 ✅ |
| `macd_extended_agg_min` | 3.87 ✅ |
| `multi_timeframe_pca_pc1` | 3.77 ✅ |
| `regime_agg_max` | 3.63 ✅ |
| `multi_timeframe_agg_mean` | 3.53 ✅ |
| `trend_agg_min` | 2.56 ✅ |
| `microstructure_agg_min` | 2.54 ✅ |
| `volatility_pca_pc1` | 2.53 ✅ |
| `momentum_agg_min` | 2.46 ✅ |
| `volatility_agg_min` | 2.40 ✅ |
| `volume_pca_pc1` | 2.19 ✅ |
| `regime_agg_min` | 2.11 ✅ |
| `ichimoku_agg_range` | 1.86 ✅ |
| `macd_extended_agg_range` | 1.79 ✅ |
| `volume_agg_min` | 1.56 ✅ |
| `sequence_patterns_agg_range` | 1.23 ✅ |
| `time_agg_min` | 1.16 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.04094, top_mi=0.0799, max_vif=9.83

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

![joint_returns_agg_max](plots/joint_returns_agg_max.png)

![joint_time_agg_min](plots/joint_time_agg_min.png)

![joint_trend_agg_min](plots/joint_trend_agg_min.png)
