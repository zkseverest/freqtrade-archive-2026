# Feature Lab: mp_20260523_115604_ETH_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **68**
- After MI top-N: **68**
- After permutation importance: **18**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `multi_timeframe_pca_pc1` | 0.01191 | 0.1230 |
| 2 | `volume_agg_min` | 0.00701 | 0.0575 |
| 3 | `regime_agg_min` | 0.00645 | 0.0096 |
| 4 | `multi_timeframe_agg_min` | 0.00500 | 0.1821 |
| 5 | `regime_agg_mean` | 0.00475 | 0.0010 |
| 6 | `swing_position_pca_pc1` | 0.00326 | 0.0000 |
| 7 | `macd_extended_pca_pc2` | 0.00258 | 0.0000 |
| 8 | `regime_agg_max` | 0.00178 | 0.0028 |
| 9 | `time_agg_min` | 0.00134 | 0.0164 |
| 10 | `sequence_patterns_agg_mean` | 0.00075 | 0.0065 |
| 11 | `swing_position_agg_range` | 0.00069 | 0.0232 |
| 12 | `returns_pca_pc2` | 0.00059 | 0.0000 |
| 13 | `trend_agg_max` | 0.00057 | 0.0012 |
| 14 | `microstructure_agg_min` | 0.00039 | 0.0288 |
| 15 | `time_agg_range` | 0.00018 | 0.0353 |
| 16 | `volatility_agg_range` | 0.00008 | 0.0100 |
| 17 | `swing_position_agg_min` | 0.00005 | 0.0030 |
| 18 | `ichimoku_pca_pc1` | 0.00003 | 0.0050 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `regime_agg_max` | 6.58 ⚠️ |
| `swing_position_pca_pc1` | 6.37 ⚠️ |
| `regime_agg_mean` | 6.17 ⚠️ |
| `ichimoku_pca_pc1` | 5.43 ⚠️ |
| `swing_position_agg_min` | 4.81 ✅ |
| `multi_timeframe_pca_pc1` | 4.23 ✅ |
| `multi_timeframe_agg_min` | 2.61 ✅ |
| `microstructure_agg_min` | 2.04 ✅ |
| `volatility_agg_range` | 1.83 ✅ |
| `trend_agg_max` | 1.76 ✅ |
| `macd_extended_pca_pc2` | 1.68 ✅ |
| `regime_agg_min` | 1.49 ✅ |
| `volume_agg_min` | 1.44 ✅ |
| `sequence_patterns_agg_mean` | 1.37 ✅ |
| `returns_pca_pc2` | 1.25 ✅ |
| `swing_position_agg_range` | 1.22 ✅ |
| `time_agg_range` | 1.13 ✅ |
| `time_agg_min` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=18, top_perm=0.01191, top_mi=0.1821, max_vif=6.58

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

![joint_regime_agg_min](plots/joint_regime_agg_min.png)

![joint_volume_agg_min](plots/joint_volume_agg_min.png)
