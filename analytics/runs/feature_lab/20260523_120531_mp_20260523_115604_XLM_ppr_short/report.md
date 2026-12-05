# Feature Lab: mp_20260523_115604_XLM_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `XLM/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **60**
- After MI top-N: **60**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `multi_timeframe_agg_mean` | 0.03004 | 0.0000 |
| 2 | `volatility_agg_range` | 0.01435 | 0.0000 |
| 3 | `trend_agg_max` | 0.01402 | 0.0616 |
| 4 | `time_pca_pc2` | 0.00935 | 0.0000 |
| 5 | `swing_position_agg_range` | 0.00865 | 0.0000 |
| 6 | `returns_agg_max` | 0.00804 | 0.0299 |
| 7 | `volume_pca_pc2` | 0.00767 | 0.0450 |
| 8 | `returns_pca_pc1` | 0.00751 | 0.0042 |
| 9 | `microstructure_pca_pc2` | 0.00601 | 0.0138 |
| 10 | `sequence_patterns_agg_mean` | 0.00541 | 0.0611 |
| 11 | `swing_position_agg_min` | 0.00464 | 0.0000 |
| 12 | `macd_extended_agg_range` | 0.00289 | 0.0000 |
| 13 | `regime_agg_min` | 0.00264 | 0.0000 |
| 14 | `multi_timeframe_agg_min` | 0.00241 | 0.0000 |
| 15 | `trend_agg_min` | 0.00159 | 0.0246 |
| 16 | `time_agg_min` | 0.00113 | 0.0603 |
| 17 | `volatility_pca_pc1` | 0.00082 | 0.0089 |
| 18 | `returns_agg_range` | 0.00026 | 0.0000 |
| 19 | `sequence_patterns_agg_range` | 0.00019 | 0.0005 |
| 20 | `time_pca_pc1` | 0.00016 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns_agg_max` | 9.78 ⚠️ |
| `returns_pca_pc1` | 8.75 ⚠️ |
| `volume_pca_pc2` | 4.98 ✅ |
| `volatility_agg_range` | 4.59 ✅ |
| `volatility_pca_pc1` | 4.05 ✅ |
| `returns_agg_range` | 3.66 ✅ |
| `swing_position_agg_min` | 3.49 ✅ |
| `microstructure_pca_pc2` | 3.29 ✅ |
| `multi_timeframe_agg_mean` | 3.20 ✅ |
| `trend_agg_min` | 2.20 ✅ |
| `trend_agg_max` | 2.09 ✅ |
| `multi_timeframe_agg_min` | 1.66 ✅ |
| `macd_extended_agg_range` | 1.52 ✅ |
| `swing_position_agg_range` | 1.52 ✅ |
| `regime_agg_min` | 1.52 ✅ |
| `time_agg_min` | 1.41 ✅ |
| `time_pca_pc2` | 1.25 ✅ |
| `sequence_patterns_agg_range` | 1.21 ✅ |
| `time_pca_pc1` | 1.19 ✅ |
| `sequence_patterns_agg_mean` | 1.19 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.03004, top_mi=0.0616, max_vif=9.78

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

![joint_multi_timeframe_agg_mean](plots/joint_multi_timeframe_agg_mean.png)

![joint_trend_agg_max](plots/joint_trend_agg_max.png)

![joint_volatility_agg_range](plots/joint_volatility_agg_range.png)
