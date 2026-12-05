# Feature Lab: pp_near_ch_mae24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__range_m1_over_w1` | 0.01639 | 0.0316 |
| 2 | `ma_cross_context__vol_rank_200` | 0.01280 | 0.0295 |
| 3 | `ma_geometry__upper_wick` | 0.01120 | 0.0000 |
| 4 | `ma_geometry_ext__ribbon_width` | 0.00764 | 0.0000 |
| 5 | `ma_geometry__dist_pct_rank_200` | 0.00751 | 0.0000 |
| 6 | `ma_cross_context__dist_low_w2` | 0.00703 | 0.0388 |
| 7 | `ma_geometry__approach_gap` | 0.00594 | 0.0005 |
| 8 | `ma_geometry__bar_range` | 0.00401 | 0.0465 |
| 9 | `ma_cross_context__vol_x_adx` | 0.00369 | 0.0456 |
| 10 | `ma_cross_context__adx_rank_200` | 0.00322 | 0.0319 |
| 11 | `ma_geometry__close_pos_in_bar` | 0.00289 | 0.0000 |
| 12 | `ma_geometry__body_to_range` | 0.00275 | 0.0000 |
| 13 | `ma_cross_context__atr_ratio_7_28` | 0.00249 | 0.0107 |
| 14 | `ma_cross_context__bars_since_low_w1` | 0.00195 | 0.0002 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_x_adx` | 6.44 ⚠️ |
| `ma_cross_context__adx_rank_200` | 4.10 ✅ |
| `ma_cross_context__vol_rank_200` | 3.22 ✅ |
| `ma_geometry__bar_range` | 2.45 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.74 ✅ |
| `ma_geometry__body_to_range` | 1.71 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.69 ✅ |
| `ma_geometry__upper_wick` | 1.67 ✅ |
| `ma_geometry__approach_gap` | 1.57 ✅ |
| `ma_cross_context__dist_low_w2` | 1.41 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.29 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.26 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.24 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01639, top_mi=0.0465, max_vif=6.44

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

![joint_ma_cross_context_range_m1_over_w1](plots/joint_ma_cross_context_range_m1_over_w1.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
