# Feature Lab: mp_20260523_115604_NEAR_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `NEAR/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **65**
- After MI top-N: **65**
- After permutation importance: **26**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `swing_position_agg_range` | 0.01298 | 0.0137 |
| 2 | `multi_timeframe_pca_pc2` | 0.01037 | 0.0184 |
| 3 | `ichimoku_pca_pc1` | 0.00885 | 0.0000 |
| 4 | `trend_agg_min` | 0.00641 | 0.0217 |
| 5 | `swing_position_agg_mean` | 0.00612 | 0.0020 |
| 6 | `macd_extended_pca_pc1` | 0.00500 | 0.0051 |
| 7 | `regime_agg_min` | 0.00491 | 0.0138 |
| 8 | `regime_agg_mean` | 0.00445 | 0.0073 |
| 9 | `ichimoku_agg_max` | 0.00421 | 0.0211 |
| 10 | `time_agg_min` | 0.00385 | 0.0121 |
| 11 | `macd_extended_agg_range` | 0.00380 | 0.0004 |
| 12 | `volatility_agg_range` | 0.00340 | 0.0024 |
| 13 | `multi_timeframe_agg_std` | 0.00328 | 0.2985 |
| 14 | `time_agg_range` | 0.00322 | 0.0190 |
| 15 | `volatility_agg_min` | 0.00260 | 0.0256 |
| 16 | `regime_agg_max` | 0.00179 | 0.0139 |
| 17 | `momentum_agg_max` | 0.00179 | 0.0023 |
| 18 | `macd_extended_pca_pc2` | 0.00142 | 0.0000 |
| 19 | `returns_agg_std` | 0.00103 | 0.0000 |
| 20 | `swing_position_pca_pc2` | 0.00094 | 0.0037 |
| 21 | `regime_pca_pc2` | 0.00090 | 0.0007 |
| 22 | `microstructure_pca_pc2` | 0.00081 | 0.0000 |
| 23 | `microstructure_agg_max` | 0.00076 | 0.0185 |
| 24 | `sequence_patterns_agg_mean` | 0.00070 | 0.0000 |
| 25 | `sequence_patterns_pca_pc2` | 0.00062 | 0.0033 |
| 26 | `regime_pca_pc1` | 0.00051 | 0.0080 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `regime_pca_pc2` | 9.49 ⚠️ |
| `regime_agg_mean` | 9.13 ⚠️ |
| `ichimoku_pca_pc1` | 9.02 ⚠️ |
| `regime_agg_max` | 8.19 ⚠️ |
| `multi_timeframe_agg_std` | 8.03 ⚠️ |
| `macd_extended_pca_pc2` | 5.48 ⚠️ |
| `regime_pca_pc1` | 4.78 ✅ |
| `momentum_agg_max` | 4.36 ✅ |
| `ichimoku_agg_max` | 3.99 ✅ |
| `swing_position_pca_pc2` | 3.98 ✅ |
| `swing_position_agg_mean` | 3.72 ✅ |
| `swing_position_agg_range` | 3.57 ✅ |
| `volatility_agg_range` | 3.30 ✅ |
| `microstructure_agg_max` | 3.02 ✅ |
| `microstructure_pca_pc2` | 2.93 ✅ |
| `multi_timeframe_pca_pc2` | 2.58 ✅ |
| `trend_agg_min` | 2.44 ✅ |
| `regime_agg_min` | 2.15 ✅ |
| `returns_agg_std` | 2.12 ✅ |
| `sequence_patterns_pca_pc2` | 2.11 ✅ |
| `volatility_agg_min` | 1.80 ✅ |
| `macd_extended_agg_range` | 1.46 ✅ |
| `macd_extended_pca_pc1` | 1.46 ✅ |
| `sequence_patterns_agg_mean` | 1.40 ✅ |
| `time_agg_range` | 1.12 ✅ |
| `time_agg_min` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=26, top_perm=0.01298, top_mi=0.2985, max_vif=9.49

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

![joint_ichimoku_pca_pc1](plots/joint_ichimoku_pca_pc1.png)

![joint_multi_timeframe_pca_pc2](plots/joint_multi_timeframe_pca_pc2.png)

![joint_swing_position_agg_range](plots/joint_swing_position_agg_range.png)
