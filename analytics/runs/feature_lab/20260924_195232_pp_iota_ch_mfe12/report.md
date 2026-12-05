# Feature Lab: pp_iota_ch_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 20, 'long': 100, 'kind': 'wma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.01877 | 0.0000 |
| 2 | `ma_cross_context__adx_14` | 0.01657 | 0.0511 |
| 3 | `ma_cross_context__di_minus` | 0.01554 | 0.0437 |
| 4 | `ma_geometry__body_to_range` | 0.01155 | 0.0000 |
| 5 | `ma_cross_context__atr_change_10` | 0.01100 | 0.1331 |
| 6 | `ma_cross_context__adx_28` | 0.00996 | 0.0203 |
| 7 | `ma_geometry__efficiency_20` | 0.00846 | 0.0093 |
| 8 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00759 | 0.0624 |
| 9 | `ma_cross_context__bars_since_high_w1` | 0.00481 | 0.0531 |
| 10 | `ma_geometry__dist_z_50` | 0.00478 | 0.0851 |
| 11 | `ma_geometry__slope_long_3` | 0.00414 | 0.0000 |
| 12 | `ma_geometry__dist_pct_rank_200` | 0.00402 | 0.0317 |
| 13 | `ma_cross_context__cusum_fill_neg_s` | 0.00378 | 0.0291 |
| 14 | `ma_geometry__upper_wick` | 0.00329 | 0.0122 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__di_minus` | 3.92 ✅ |
| `ma_geometry__dist_z_50` | 2.59 ✅ |
| `ma_geometry__slope_long_3` | 2.57 ✅ |
| `ma_cross_context__adx_14` | 1.89 ✅ |
| `ma_geometry__efficiency_20` | 1.57 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.50 ✅ |
| `ma_cross_context__adx_28` | 1.50 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.31 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.31 ✅ |
| `ma_geometry__upper_wick` | 1.31 ✅ |
| `ma_cross_context__atr_change_10` | 1.25 ✅ |
| `ma_geometry__body_to_range` | 1.22 ✅ |
| `ma_cross_context__parkinson_20` | 1.17 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01877, top_mi=0.1331, max_vif=3.92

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

![joint_ma_cross_context_adx_14](plots/joint_ma_cross_context_adx_14.png)

![joint_ma_cross_context_di_minus](plots/joint_ma_cross_context_di_minus.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)
