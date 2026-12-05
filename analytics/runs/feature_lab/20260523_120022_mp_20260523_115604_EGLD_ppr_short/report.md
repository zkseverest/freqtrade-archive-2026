# Feature Lab: mp_20260523_115604_EGLD_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `EGLD/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **67**
- After MI top-N: **67**
- After permutation importance: **22**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `sequence_patterns_agg_std` | 0.03518 | 0.0243 |
| 2 | `returns_agg_std` | 0.01567 | 0.0629 |
| 3 | `sequence_patterns_pca_pc1` | 0.01126 | 0.0000 |
| 4 | `macd_extended_pca_pc2` | 0.00794 | 0.0160 |
| 5 | `time_pca_pc1` | 0.00790 | 0.0342 |
| 6 | `macd_extended_pca_pc1` | 0.00726 | 0.0000 |
| 7 | `macd_extended_agg_range` | 0.00681 | 0.0004 |
| 8 | `sequence_patterns_agg_range` | 0.00611 | 0.0043 |
| 9 | `regime_agg_min` | 0.00538 | 0.0000 |
| 10 | `volatility_agg_std` | 0.00537 | 0.0852 |
| 11 | `multi_timeframe_agg_mean` | 0.00475 | 0.0000 |
| 12 | `returns_agg_range` | 0.00475 | 0.0140 |
| 13 | `trend_pca_pc2` | 0.00423 | 0.0033 |
| 14 | `swing_position_agg_range` | 0.00273 | 0.0330 |
| 15 | `swing_position_agg_mean` | 0.00215 | 0.0099 |
| 16 | `microstructure_agg_range` | 0.00168 | 0.0197 |
| 17 | `volatility_pca_pc2` | 0.00109 | 0.0523 |
| 18 | `time_agg_range` | 0.00098 | 0.0000 |
| 19 | `trend_pca_pc1` | 0.00064 | 0.0261 |
| 20 | `swing_position_pca_pc2` | 0.00038 | 0.0000 |
| 21 | `ichimoku_pca_pc2` | 0.00031 | 0.0165 |
| 22 | `multi_timeframe_pca_pc1` | 0.00012 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `trend_pca_pc1` | 9.35 ⚠️ |
| `volatility_pca_pc2` | 7.87 ⚠️ |
| `returns_agg_std` | 6.12 ⚠️ |
| `swing_position_agg_mean` | 5.87 ⚠️ |
| `returns_agg_range` | 5.41 ⚠️ |
| `swing_position_agg_range` | 5.28 ⚠️ |
| `macd_extended_pca_pc2` | 5.05 ⚠️ |
| `swing_position_pca_pc2` | 4.65 ✅ |
| `sequence_patterns_agg_std` | 4.22 ✅ |
| `multi_timeframe_pca_pc1` | 3.68 ✅ |
| `sequence_patterns_agg_range` | 3.61 ✅ |
| `multi_timeframe_agg_mean` | 3.35 ✅ |
| `trend_pca_pc2` | 3.12 ✅ |
| `sequence_patterns_pca_pc1` | 2.88 ✅ |
| `volatility_agg_std` | 2.52 ✅ |
| `ichimoku_pca_pc2` | 2.14 ✅ |
| `macd_extended_agg_range` | 1.85 ✅ |
| `regime_agg_min` | 1.62 ✅ |
| `macd_extended_pca_pc1` | 1.55 ✅ |
| `microstructure_agg_range` | 1.47 ✅ |
| `time_agg_range` | 1.41 ✅ |
| `time_pca_pc1` | 1.39 ✅ |

## Decision

**MODEL_LAB** — final=22, top_perm=0.03518, top_mi=0.0852, max_vif=9.35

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

![joint_returns_agg_std](plots/joint_returns_agg_std.png)

![joint_sequence_patterns_agg_std](plots/joint_sequence_patterns_agg_std.png)

![joint_sequence_patterns_pca_pc1](plots/joint_sequence_patterns_pca_pc1.png)
