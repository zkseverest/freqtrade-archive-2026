# Feature Lab: t2_sol_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 12, 'long': 48, 'kind': 'ema'}
**Pair:** `SOL/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **88**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry_ext__ribbon_width` | 0.01050 | 0.0083 |
| 2 | `ma_geometry_ext__px_vs_xlong` | 0.00681 | 0.0441 |
| 3 | `ma_cross_context__pos_in_w2` | 0.00650 | 0.0115 |
| 4 | `ma_geometry__upper_wick` | 0.00434 | 0.0000 |
| 5 | `ma_geometry_ext__dist_curv_10` | 0.00394 | 0.0815 |
| 6 | `ma_cross_context__dist_high_w1` | 0.00341 | 0.0073 |
| 7 | `ma_geometry__dist_pct_rank_200` | 0.00287 | 0.0000 |
| 8 | `ma_cross_context__vol_rank_200` | 0.00284 | 0.0000 |
| 9 | `ma_cross_context__cusum_fill_neg_f` | 0.00231 | 0.0074 |
| 10 | `ma_cross_context__cusum_bars_since_f` | 0.00142 | 0.0146 |
| 11 | `ma_cross_context__dist_low_m1` | 0.00125 | 0.0013 |
| 12 | `ma_geometry__dist_lag5` | 0.00112 | 0.0202 |
| 13 | `ma_geometry__close_pos_in_bar` | 0.00054 | 0.0000 |
| 14 | `ma_geometry_ext__ribbon_order` | 0.00047 | 0.0334 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 7.27 ⚠️ |
| `ma_geometry_ext__dist_curv_10` | 4.85 ✅ |
| `ma_cross_context__dist_high_w1` | 2.75 ✅ |
| `ma_geometry__dist_lag5` | 2.73 ✅ |
| `ma_geometry_ext__ribbon_order` | 2.41 ✅ |
| `ma_cross_context__pos_in_w2` | 2.37 ✅ |
| `ma_cross_context__dist_low_m1` | 2.19 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.97 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.91 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.48 ✅ |
| `ma_cross_context__vol_rank_200` | 1.47 ✅ |
| `ma_geometry__upper_wick` | 1.29 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.18 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.17 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01050, top_mi=0.0815, max_vif=7.27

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

![joint_ma_cross_context_pos_in_w2](plots/joint_ma_cross_context_pos_in_w2.png)

![joint_ma_geometry_ext_px_vs_xlong](plots/joint_ma_geometry_ext_px_vs_xlong.png)

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)
