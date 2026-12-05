# Feature Lab: mp_20260523_115604_ARPA_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ARPA/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **63**
- After MI top-N: **63**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `regime_pca_pc2` | 0.03716 | 0.0076 |
| 2 | `macd_extended_pca_pc1` | 0.02952 | 0.0163 |
| 3 | `returns_pca_pc2` | 0.02621 | 0.0000 |
| 4 | `volume_pca_pc1` | 0.00997 | 0.0297 |
| 5 | `swing_position_agg_mean` | 0.00986 | 0.0422 |
| 6 | `sequence_patterns_agg_min` | 0.00687 | 0.0000 |
| 7 | `time_agg_min` | 0.00634 | 0.0467 |
| 8 | `ichimoku_agg_range` | 0.00611 | 0.0000 |
| 9 | `macd_extended_pca_pc2` | 0.00442 | 0.0216 |
| 10 | `microstructure_agg_range` | 0.00404 | 0.0459 |
| 11 | `macd_extended_agg_min` | 0.00337 | 0.0824 |
| 12 | `macd_extended_agg_range` | 0.00304 | 0.0155 |
| 13 | `trend_pca_pc1` | 0.00273 | 0.0474 |
| 14 | `sequence_patterns_agg_mean` | 0.00263 | 0.0133 |
| 15 | `regime_agg_std` | 0.00210 | 0.0122 |
| 16 | `swing_position_agg_min` | 0.00166 | 0.0201 |
| 17 | `microstructure_pca_pc2` | 0.00117 | 0.0000 |
| 18 | `ichimoku_agg_min` | 0.00009 | 0.0175 |
| 19 | `multi_timeframe_agg_std` | 0.00002 | 0.0225 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ichimoku_agg_min` | 9.84 ⚠️ |
| `trend_pca_pc1` | 8.88 ⚠️ |
| `macd_extended_pca_pc2` | 6.79 ⚠️ |
| `ichimoku_agg_range` | 6.73 ⚠️ |
| `macd_extended_agg_min` | 5.27 ⚠️ |
| `regime_pca_pc2` | 4.80 ✅ |
| `microstructure_pca_pc2` | 3.37 ✅ |
| `macd_extended_pca_pc1` | 2.97 ✅ |
| `multi_timeframe_agg_std` | 2.97 ✅ |
| `swing_position_agg_min` | 2.88 ✅ |
| `microstructure_agg_range` | 2.08 ✅ |
| `macd_extended_agg_range` | 2.08 ✅ |
| `swing_position_agg_mean` | 2.08 ✅ |
| `regime_agg_std` | 1.93 ✅ |
| `sequence_patterns_agg_min` | 1.84 ✅ |
| `sequence_patterns_agg_mean` | 1.75 ✅ |
| `returns_pca_pc2` | 1.53 ✅ |
| `volume_pca_pc1` | 1.40 ✅ |
| `time_agg_min` | 1.25 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.03716, top_mi=0.0824, max_vif=9.84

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

![joint_macd_extended_pca_pc1](plots/joint_macd_extended_pca_pc1.png)

![joint_regime_pca_pc2](plots/joint_regime_pca_pc2.png)

![joint_returns_pca_pc2](plots/joint_returns_pca_pc2.png)
