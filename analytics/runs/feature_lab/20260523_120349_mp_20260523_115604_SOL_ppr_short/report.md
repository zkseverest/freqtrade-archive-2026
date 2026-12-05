# Feature Lab: mp_20260523_115604_SOL_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `SOL/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **64**
- After MI top-N: **64**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `regime_agg_min` | 0.01522 | 0.0331 |
| 2 | `volatility_agg_range` | 0.01507 | 0.0022 |
| 3 | `microstructure_agg_range` | 0.01210 | 0.0000 |
| 4 | `volume_pca_pc1` | 0.01056 | 0.0234 |
| 5 | `time_agg_min` | 0.00940 | 0.0000 |
| 6 | `sequence_patterns_agg_std` | 0.00805 | 0.0000 |
| 7 | `macd_extended_pca_pc2` | 0.00641 | 0.0000 |
| 8 | `trend_agg_min` | 0.00550 | 0.0001 |
| 9 | `returns_agg_range` | 0.00505 | 0.0594 |
| 10 | `time_pca_pc1` | 0.00478 | 0.0759 |
| 11 | `regime_pca_pc2` | 0.00453 | 0.0000 |
| 12 | `returns_agg_mean` | 0.00448 | 0.0000 |
| 13 | `multi_timeframe_agg_std` | 0.00353 | 0.0000 |
| 14 | `microstructure_agg_mean` | 0.00309 | 0.0099 |
| 15 | `returns_agg_std` | 0.00250 | 0.0000 |
| 16 | `macd_extended_pca_pc1` | 0.00244 | 0.0000 |
| 17 | `time_pca_pc2` | 0.00190 | 0.0292 |
| 18 | `trend_agg_mean` | 0.00152 | 0.0000 |
| 19 | `sequence_patterns_pca_pc1` | 0.00127 | 0.0328 |
| 20 | `multi_timeframe_agg_min` | 0.00017 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns_agg_std` | 7.83 ⚠️ |
| `returns_agg_mean` | 7.83 ⚠️ |
| `returns_agg_range` | 6.95 ⚠️ |
| `macd_extended_pca_pc2` | 4.91 ✅ |
| `trend_agg_mean` | 3.57 ✅ |
| `trend_agg_min` | 3.46 ✅ |
| `multi_timeframe_agg_std` | 3.38 ✅ |
| `regime_pca_pc2` | 3.30 ✅ |
| `microstructure_agg_mean` | 2.89 ✅ |
| `macd_extended_pca_pc1` | 2.54 ✅ |
| `volatility_agg_range` | 2.39 ✅ |
| `sequence_patterns_pca_pc1` | 2.26 ✅ |
| `volume_pca_pc1` | 2.07 ✅ |
| `sequence_patterns_agg_std` | 1.60 ✅ |
| `multi_timeframe_agg_min` | 1.52 ✅ |
| `microstructure_agg_range` | 1.51 ✅ |
| `regime_agg_min` | 1.43 ✅ |
| `time_pca_pc1` | 1.28 ✅ |
| `time_pca_pc2` | 1.26 ✅ |
| `time_agg_min` | 1.19 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.01522, top_mi=0.0759, max_vif=7.83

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

![joint_regime_agg_min](plots/joint_regime_agg_min.png)

![joint_volatility_agg_range](plots/joint_volatility_agg_range.png)
