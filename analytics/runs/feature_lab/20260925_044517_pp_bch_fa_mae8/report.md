# Feature Lab: pp_bch_fa_mae8

**Target:** `ma_cross_quality` {'horizon': 8, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_pos_20` | 0.01097 | 0.0343 |
| 2 | `ma_cross_context__pos_in_w1` | 0.00977 | 0.0058 |
| 3 | `ma_geometry__dist_pct_rank_200` | 0.00694 | 0.0403 |
| 4 | `ma_geometry__slope_long_20` | 0.00650 | 0.0000 |
| 5 | `ma_cross_context__di_plus` | 0.00628 | 0.0106 |
| 6 | `ma_geometry__body` | 0.00517 | 0.0231 |
| 7 | `ma_geometry__bar_above_long` | 0.00398 | 0.0000 |
| 8 | `ma_geometry_ext__ribbon_width` | 0.00339 | 0.0354 |
| 9 | `ma_geometry__efficiency_20` | 0.00310 | 0.0000 |
| 10 | `ma_geometry__body_to_range` | 0.00295 | 0.0000 |
| 11 | `ma_cross_context__bb_width_rank_200` | 0.00292 | 0.0330 |
| 12 | `ma_cross_context__atr_ratio_7_28` | 0.00235 | 0.0166 |
| 13 | `ma_cross_context__cusum_bars_since_s` | 0.00190 | 0.0359 |
| 14 | `ma_cross_context__dist_high_m1` | 0.00162 | 0.0214 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_pos_20` | 5.47 ⚠️ |
| `ma_geometry__body` | 4.17 ✅ |
| `ma_cross_context__pos_in_w1` | 3.66 ✅ |
| `ma_geometry__slope_long_20` | 3.27 ✅ |
| `ma_geometry__bar_above_long` | 2.50 ✅ |
| `ma_cross_context__di_plus` | 2.36 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.77 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.71 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.56 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.43 ✅ |
| `ma_geometry__efficiency_20` | 1.42 ✅ |
| `ma_cross_context__dist_high_m1` | 1.27 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.25 ✅ |
| `ma_geometry__body_to_range` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01097, top_mi=0.0403, max_vif=5.47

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

![joint_ma_cross_context_bb_pos_20](plots/joint_ma_cross_context_bb_pos_20.png)

![joint_ma_cross_context_pos_in_w1](plots/joint_ma_cross_context_pos_in_w1.png)

![joint_ma_geometry_dist_pct_rank_200](plots/joint_ma_geometry_dist_pct_rank_200.png)
