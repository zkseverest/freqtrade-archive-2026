# Feature Lab: mp_20260523_115604_QTUM_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `QTUM/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **63**
- After MI top-N: **63**
- After permutation importance: **22**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ichimoku_agg_min` | 0.00837 | 0.0256 |
| 2 | `macd_extended_agg_range` | 0.00778 | 0.0148 |
| 3 | `time_agg_min` | 0.00597 | 0.0233 |
| 4 | `momentum_agg_range` | 0.00573 | 0.0000 |
| 5 | `swing_position_agg_range` | 0.00503 | 0.0000 |
| 6 | `multi_timeframe_agg_mean` | 0.00456 | 0.0265 |
| 7 | `returns_agg_min` | 0.00453 | 0.0062 |
| 8 | `ichimoku_agg_range` | 0.00452 | 0.0033 |
| 9 | `volume_agg_max` | 0.00421 | 0.0816 |
| 10 | `swing_position_pca_pc2` | 0.00408 | 0.0155 |
| 11 | `regime_agg_mean` | 0.00341 | 0.0000 |
| 12 | `volatility_agg_mean` | 0.00281 | 0.0050 |
| 13 | `macd_extended_agg_min` | 0.00243 | 0.0053 |
| 14 | `multi_timeframe_agg_min` | 0.00153 | 0.1242 |
| 15 | `sequence_patterns_agg_mean` | 0.00119 | 0.0000 |
| 16 | `microstructure_agg_mean` | 0.00078 | 0.0172 |
| 17 | `swing_position_agg_mean` | 0.00054 | 0.0093 |
| 18 | `regime_agg_max` | 0.00053 | 0.0059 |
| 19 | `macd_extended_pca_pc2` | 0.00039 | 0.0118 |
| 20 | `sequence_patterns_pca_pc2` | 0.00036 | 0.0000 |
| 21 | `macd_extended_pca_pc1` | 0.00024 | 0.0099 |
| 22 | `sequence_patterns_agg_min` | 0.00011 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ichimoku_agg_min` | 8.32 ⚠️ |
| `regime_agg_max` | 7.14 ⚠️ |
| `regime_agg_mean` | 6.37 ⚠️ |
| `macd_extended_agg_min` | 5.71 ⚠️ |
| `macd_extended_pca_pc2` | 5.57 ⚠️ |
| `ichimoku_agg_range` | 4.86 ✅ |
| `returns_agg_min` | 4.44 ✅ |
| `swing_position_agg_mean` | 3.93 ✅ |
| `swing_position_pca_pc2` | 3.61 ✅ |
| `swing_position_agg_range` | 3.36 ✅ |
| `volatility_agg_mean` | 2.92 ✅ |
| `multi_timeframe_agg_mean` | 2.65 ✅ |
| `momentum_agg_range` | 2.23 ✅ |
| `sequence_patterns_agg_min` | 1.88 ✅ |
| `multi_timeframe_agg_min` | 1.83 ✅ |
| `macd_extended_agg_range` | 1.78 ✅ |
| `macd_extended_pca_pc1` | 1.63 ✅ |
| `sequence_patterns_pca_pc2` | 1.61 ✅ |
| `sequence_patterns_agg_mean` | 1.30 ✅ |
| `microstructure_agg_mean` | 1.28 ✅ |
| `volume_agg_max` | 1.15 ✅ |
| `time_agg_min` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=22, top_perm=0.00837, top_mi=0.1242, max_vif=8.32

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

![joint_ichimoku_agg_min](plots/joint_ichimoku_agg_min.png)

![joint_macd_extended_agg_range](plots/joint_macd_extended_agg_range.png)

![joint_time_agg_min](plots/joint_time_agg_min.png)
