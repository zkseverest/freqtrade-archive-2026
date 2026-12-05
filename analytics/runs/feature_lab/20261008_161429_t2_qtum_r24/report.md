# Feature Lab: t2_qtum_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 3.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `QTUM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **99**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_rank_200` | 0.00853 | 0.1120 |
| 2 | `ma_geometry__dist_acc` | 0.00566 | 0.0119 |
| 3 | `ma_cross_context__adx_28` | 0.00469 | 0.0314 |
| 4 | `ma_cross_context__dist_low_w1` | 0.00466 | 0.0326 |
| 5 | `ma_cross_context__cusum_fill_pos_s` | 0.00437 | 0.0088 |
| 6 | `ma_cross_context__range_w1` | 0.00271 | 0.0148 |
| 7 | `ma_geometry__slope_short_streak` | 0.00219 | 0.0394 |
| 8 | `ma_cross_context__cusum_bars_since_s` | 0.00215 | 0.0378 |
| 9 | `ma_cross_context__adx_14` | 0.00160 | 0.0280 |
| 10 | `ma_cross_context__pos_in_m1` | 0.00148 | 0.0335 |
| 11 | `ma_cross_context__bars_since_high_w1` | 0.00125 | 0.0161 |
| 12 | `ma_cross_context__cusum_fill_neg_s` | 0.00099 | 0.0169 |
| 13 | `ma_geometry__px_vs_short_pct` | 0.00079 | 0.0672 |
| 14 | `ma_cross_context__vol_rank_200` | 0.00072 | 0.2413 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_bars_since_s` | 3.65 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 3.42 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 3.38 ✅ |
| `ma_cross_context__adx_28` | 3.06 ✅ |
| `ma_cross_context__dist_low_w1` | 2.86 ✅ |
| `ma_cross_context__adx_14` | 2.74 ✅ |
| `ma_cross_context__range_w1` | 2.56 ✅ |
| `ma_cross_context__vol_rank_200` | 2.51 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.36 ✅ |
| `ma_geometry__px_vs_short_pct` | 2.19 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.81 ✅ |
| `ma_cross_context__pos_in_m1` | 1.64 ✅ |
| `ma_geometry__dist_acc` | 1.53 ✅ |
| `ma_geometry__slope_short_streak` | 1.38 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00853, top_mi=0.2413, max_vif=3.65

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

![joint_ma_cross_context_adx_28](plots/joint_ma_cross_context_adx_28.png)

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_geometry_dist_acc](plots/joint_ma_geometry_dist_acc.png)
