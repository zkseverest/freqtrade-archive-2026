# Feature Lab: pp_dot_fa_mrg24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 1.5, 'mode': 'margin', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.01633 | 0.0251 |
| 2 | `ma_cross_context__atr_change_10` | 0.01560 | 0.0152 |
| 3 | `ma_cross_context__bb_width_rank_200` | 0.01028 | 0.0540 |
| 4 | `ma_geometry__upper_wick` | 0.00917 | 0.0320 |
| 5 | `ma_cross_context__pos_in_w2` | 0.00907 | 0.0363 |
| 6 | `ma_cross_context__gap_low_w1_m1` | 0.00588 | 0.0273 |
| 7 | `ma_cross_context__di_agree_dir` | 0.00453 | 0.0185 |
| 8 | `ma_geometry__body` | 0.00380 | 0.0000 |
| 9 | `ma_geometry_ext__slope_short_std_20` | 0.00369 | 0.0173 |
| 10 | `ma_geometry__approach_gap` | 0.00334 | 0.0265 |
| 11 | `ma_cross_context__rvol_ratio_10_50` | 0.00331 | 0.0367 |
| 12 | `ma_geometry_ext__atr_vs_dist` | 0.00276 | 0.0014 |
| 13 | `ma_geometry_ext__curv_long_10` | 0.00218 | 0.0068 |
| 14 | `ma_geometry__efficiency_20` | 0.00173 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__atr_change_10` | 2.28 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.18 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.02 ✅ |
| `ma_cross_context__pos_in_w2` | 1.71 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.68 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.39 ✅ |
| `ma_cross_context__parkinson_20` | 1.38 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.23 ✅ |
| `ma_cross_context__di_agree_dir` | 1.18 ✅ |
| `ma_geometry__approach_gap` | 1.18 ✅ |
| `ma_geometry__efficiency_20` | 1.17 ✅ |
| `ma_geometry__body` | 1.17 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.16 ✅ |
| `ma_geometry__upper_wick` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01633, top_mi=0.0540, max_vif=2.28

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

![joint_ma_cross_context_atr_change_10](plots/joint_ma_cross_context_atr_change_10.png)

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)
