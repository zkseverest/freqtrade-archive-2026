# Feature Lab: t2_ada_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.5, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 12, 'long': 48, 'kind': 'ema'}
**Pair:** `ADA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__lower_wick` | 0.03989 | 0.0000 |
| 2 | `ma_cross_context__bb_width_20` | 0.02655 | 0.1116 |
| 3 | `ma_cross_context__adx_change_1` | 0.01875 | 0.0434 |
| 4 | `ma_cross_context__pos_in_w2` | 0.01708 | 0.0615 |
| 5 | `ma_geometry__bar_range` | 0.01674 | 0.0026 |
| 6 | `ma_cross_context__cusum_fill_neg_s` | 0.01387 | 0.0071 |
| 7 | `ma_geometry__upper_wick` | 0.00745 | 0.0582 |
| 8 | `ma_cross_context__parkinson_20` | 0.00679 | 0.1553 |
| 9 | `ma_cross_context__bars_since_high_w1` | 0.00603 | 0.0575 |
| 10 | `ma_cross_context__cusum_bars_since_f` | 0.00583 | 0.0332 |
| 11 | `ma_cross_context__adx_rank_200` | 0.00450 | 0.0178 |
| 12 | `ma_cross_context__cusum_rate_96` | 0.00422 | 0.0915 |
| 13 | `ma_geometry__close_pos_in_bar` | 0.00360 | 0.0000 |
| 14 | `ma_cross_context__gap_high_w1_m1` | 0.00290 | 0.0247 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 4.23 ✅ |
| `ma_cross_context__parkinson_20` | 3.85 ✅ |
| `ma_geometry__bar_range` | 1.95 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.64 ✅ |
| `ma_cross_context__pos_in_w2` | 1.58 ✅ |
| `ma_geometry__lower_wick` | 1.58 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.50 ✅ |
| `ma_cross_context__adx_change_1` | 1.43 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.40 ✅ |
| `ma_geometry__upper_wick` | 1.39 ✅ |
| `ma_cross_context__adx_rank_200` | 1.35 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.34 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.28 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03989, top_mi=0.1553, max_vif=4.23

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

![joint_ma_cross_context_adx_change_1](plots/joint_ma_cross_context_adx_change_1.png)

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
