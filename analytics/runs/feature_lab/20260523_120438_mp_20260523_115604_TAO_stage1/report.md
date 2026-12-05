# Feature Lab: mp_20260523_115604_TAO_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `TAO/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **65**
- After MI top-N: **65**
- After permutation importance: **22**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `macd_extended_agg_min` | 0.02821 | 0.0000 |
| 2 | `momentum_agg_max` | 0.01661 | 0.0105 |
| 3 | `volume_agg_min` | 0.01036 | 0.0505 |
| 4 | `multi_timeframe_pca_pc2` | 0.00837 | 0.0210 |
| 5 | `volume_pca_pc2` | 0.00652 | 0.0012 |
| 6 | `regime_agg_min` | 0.00398 | 0.0145 |
| 7 | `volatility_agg_std` | 0.00351 | 0.0052 |
| 8 | `microstructure_agg_min` | 0.00340 | 0.0173 |
| 9 | `macd_extended_pca_pc1` | 0.00288 | 0.0152 |
| 10 | `microstructure_pca_pc2` | 0.00260 | 0.0000 |
| 11 | `multi_timeframe_pca_pc1` | 0.00238 | 0.0441 |
| 12 | `time_agg_min` | 0.00220 | 0.0297 |
| 13 | `regime_agg_max` | 0.00169 | 0.0000 |
| 14 | `swing_position_agg_std` | 0.00167 | 0.0155 |
| 15 | `swing_position_agg_mean` | 0.00166 | 0.0133 |
| 16 | `volatility_agg_min` | 0.00097 | 0.0209 |
| 17 | `momentum_agg_range` | 0.00078 | 0.0077 |
| 18 | `multi_timeframe_agg_mean` | 0.00054 | 0.0441 |
| 19 | `microstructure_agg_max` | 0.00032 | 0.0009 |
| 20 | `swing_position_pca_pc2` | 0.00031 | 0.0030 |
| 21 | `regime_pca_pc1` | 0.00026 | 0.0050 |
| 22 | `volume_agg_max` | 0.00022 | 0.0104 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `swing_position_agg_mean` | 6.91 ⚠️ |
| `swing_position_agg_std` | 6.56 ⚠️ |
| `regime_agg_max` | 4.64 ✅ |
| `volume_pca_pc2` | 4.56 ✅ |
| `regime_pca_pc1` | 4.49 ✅ |
| `multi_timeframe_pca_pc1` | 4.23 ✅ |
| `momentum_agg_max` | 4.22 ✅ |
| `swing_position_pca_pc2` | 3.77 ✅ |
| `multi_timeframe_agg_mean` | 3.10 ✅ |
| `macd_extended_agg_min` | 3.06 ✅ |
| `multi_timeframe_pca_pc2` | 3.06 ✅ |
| `volatility_agg_std` | 2.99 ✅ |
| `momentum_agg_range` | 2.75 ✅ |
| `microstructure_agg_min` | 2.54 ✅ |
| `volume_agg_max` | 2.42 ✅ |
| `microstructure_pca_pc2` | 2.04 ✅ |
| `microstructure_agg_max` | 1.88 ✅ |
| `macd_extended_pca_pc1` | 1.42 ✅ |
| `volatility_agg_min` | 1.40 ✅ |
| `volume_agg_min` | 1.37 ✅ |
| `regime_agg_min` | 1.16 ✅ |
| `time_agg_min` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=22, top_perm=0.02821, top_mi=0.0505, max_vif=6.91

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

![joint_macd_extended_agg_min](plots/joint_macd_extended_agg_min.png)

![joint_momentum_agg_max](plots/joint_momentum_agg_max.png)

![joint_volume_agg_min](plots/joint_volume_agg_min.png)
