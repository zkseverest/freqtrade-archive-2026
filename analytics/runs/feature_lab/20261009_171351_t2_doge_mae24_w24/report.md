# Feature Lab: t2_doge_mae24_w24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `DOGE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **95**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__efficiency_20` | 0.02874 | 0.0592 |
| 2 | `ma_cross_context__dist_low_w2` | 0.02404 | 0.0358 |
| 3 | `ma_cross_context__bb_width_20` | 0.02064 | 0.0558 |
| 4 | `ma_cross_context__vol_rank_200` | 0.01496 | 0.0215 |
| 5 | `ma_cross_context__cusum_bars_since_s` | 0.00950 | 0.0181 |
| 6 | `ma_geometry__upper_wick` | 0.00932 | 0.0071 |
| 7 | `ma_cross_context__pos_in_w1` | 0.00606 | 0.0037 |
| 8 | `ma_cross_context__atr_ratio_7_28` | 0.00600 | 0.0167 |
| 9 | `ma_cross_context__atr_change_10` | 0.00559 | 0.0914 |
| 10 | `ma_geometry__slope_short_r2_10` | 0.00502 | 0.0141 |
| 11 | `ma_geometry_ext__px_above_short_frac_20` | 0.00453 | 0.0038 |
| 12 | `ma_geometry__slope_short_streak` | 0.00374 | 0.0000 |
| 13 | `ma_geometry__n_cross_50` | 0.00362 | 0.0000 |
| 14 | `ma_geometry__body_to_range` | 0.00337 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__atr_ratio_7_28` | 4.19 ✅ |
| `ma_cross_context__atr_change_10` | 4.17 ✅ |
| `ma_cross_context__vol_rank_200` | 1.84 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.55 ✅ |
| `ma_cross_context__bb_width_20` | 1.47 ✅ |
| `ma_cross_context__pos_in_w1` | 1.33 ✅ |
| `ma_cross_context__dist_low_w2` | 1.31 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.25 ✅ |
| `ma_geometry__efficiency_20` | 1.24 ✅ |
| `ma_geometry__slope_short_streak` | 1.23 ✅ |
| `ma_geometry__upper_wick` | 1.21 ✅ |
| `ma_geometry__body_to_range` | 1.20 ✅ |
| `ma_geometry__n_cross_50` | 1.17 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.17 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02874, top_mi=0.0914, max_vif=4.19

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)
