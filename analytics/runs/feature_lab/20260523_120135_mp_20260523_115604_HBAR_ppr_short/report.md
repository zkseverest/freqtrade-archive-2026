# Feature Lab: mp_20260523_115604_HBAR_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `HBAR/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **66**
- After MI top-N: **66**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `returns_agg_max` | 0.01338 | 0.0820 |
| 2 | `sequence_patterns_agg_mean` | 0.01299 | 0.0000 |
| 3 | `time_agg_min` | 0.01137 | 0.0260 |
| 4 | `ichimoku_agg_max` | 0.00996 | 0.0384 |
| 5 | `volume_pca_pc1` | 0.00900 | 0.0609 |
| 6 | `volume_pca_pc2` | 0.00809 | 0.0000 |
| 7 | `volatility_agg_range` | 0.00570 | 0.0000 |
| 8 | `macd_extended_agg_min` | 0.00394 | 0.0000 |
| 9 | `multi_timeframe_agg_range` | 0.00376 | 0.0056 |
| 10 | `microstructure_agg_mean` | 0.00312 | 0.0000 |
| 11 | `ichimoku_agg_min` | 0.00242 | 0.0000 |
| 12 | `sequence_patterns_pca_pc2` | 0.00239 | 0.0303 |
| 13 | `volume_agg_max` | 0.00223 | 0.0947 |
| 14 | `regime_agg_min` | 0.00116 | 0.0247 |
| 15 | `time_pca_pc1` | 0.00112 | 0.0355 |
| 16 | `volatility_pca_pc2` | 0.00081 | 0.0308 |
| 17 | `volatility_agg_min` | 0.00070 | 0.0000 |
| 18 | `multi_timeframe_agg_std` | 0.00046 | 0.0000 |
| 19 | `regime_agg_max` | 0.00044 | 0.0000 |
| 20 | `time_agg_range` | 0.00019 | 0.0808 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe_agg_range` | 9.64 ⚠️ |
| `multi_timeframe_agg_std` | 8.01 ⚠️ |
| `volatility_pca_pc2` | 7.31 ⚠️ |
| `returns_agg_max` | 6.50 ⚠️ |
| `volume_pca_pc2` | 4.83 ✅ |
| `macd_extended_agg_min` | 3.42 ✅ |
| `ichimoku_agg_min` | 3.33 ✅ |
| `volatility_agg_range` | 2.27 ✅ |
| `ichimoku_agg_max` | 1.98 ✅ |
| `microstructure_agg_mean` | 1.94 ✅ |
| `sequence_patterns_pca_pc2` | 1.92 ✅ |
| `volatility_agg_min` | 1.89 ✅ |
| `time_pca_pc1` | 1.74 ✅ |
| `volume_pca_pc1` | 1.62 ✅ |
| `regime_agg_max` | 1.54 ✅ |
| `sequence_patterns_agg_mean` | 1.51 ✅ |
| `time_agg_range` | 1.45 ✅ |
| `regime_agg_min` | 1.38 ✅ |
| `volume_agg_max` | 1.37 ✅ |
| `time_agg_min` | 1.21 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.01338, top_mi=0.0947, max_vif=9.64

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

![joint_sequence_patterns_agg_mean](plots/joint_sequence_patterns_agg_mean.png)

![joint_time_agg_min](plots/joint_time_agg_min.png)
