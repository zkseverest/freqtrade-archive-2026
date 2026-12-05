# Feature Lab: mp_20260523_115604_AAVE_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `AAVE/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **REWORK**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **66**
- After MI top-N: **66**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `regime_agg_min` | 0.00331 | 0.0261 |
| 2 | `multi_timeframe_pca_pc1` | 0.00246 | 0.0747 |
| 3 | `swing_position_agg_min` | 0.00216 | 0.0000 |
| 4 | `returns_pca_pc2` | 0.00188 | 0.0021 |
| 5 | `returns_pca_pc1` | 0.00147 | 0.0103 |
| 6 | `trend_agg_range` | 0.00117 | 0.0000 |
| 7 | `volatility_agg_mean` | 0.00107 | 0.0086 |
| 8 | `returns_agg_std` | 0.00075 | 0.0025 |
| 9 | `macd_extended_agg_range` | 0.00054 | 0.0038 |
| 10 | `ichimoku_pca_pc1` | 0.00054 | 0.0017 |
| 11 | `ichimoku_agg_range` | 0.00050 | 0.0037 |
| 12 | `regime_agg_std` | 0.00042 | 0.0077 |
| 13 | `sequence_patterns_pca_pc1` | 0.00024 | 0.0000 |
| 14 | `microstructure_pca_pc2` | 0.00004 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns_pca_pc1` | 5.28 ⚠️ |
| `ichimoku_pca_pc1` | 3.94 ✅ |
| `swing_position_agg_min` | 3.50 ✅ |
| `sequence_patterns_pca_pc1` | 3.05 ✅ |
| `volatility_agg_mean` | 2.75 ✅ |
| `trend_agg_range` | 2.23 ✅ |
| `regime_agg_std` | 1.74 ✅ |
| `multi_timeframe_pca_pc1` | 1.53 ✅ |
| `ichimoku_agg_range` | 1.47 ✅ |
| `macd_extended_agg_range` | 1.46 ✅ |
| `microstructure_pca_pc2` | 1.45 ✅ |
| `returns_agg_std` | 1.42 ✅ |
| `returns_pca_pc2` | 1.39 ✅ |
| `regime_agg_min` | 1.26 ✅ |

## Decision

**REWORK** — final=14, top_perm=0.00331, top_mi=0.0747, max_vif=5.28

**Next steps:**
- Добавить группу фич (microstructure / regime / derivatives)
- Снизить corr_threshold до 0.90 для большего разнообразия
- Увеличить mi_top_n до 50
- Попробовать use_reduced=false (сырые фичи без PCA)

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

![joint_swing_position_agg_min](plots/joint_swing_position_agg_min.png)
