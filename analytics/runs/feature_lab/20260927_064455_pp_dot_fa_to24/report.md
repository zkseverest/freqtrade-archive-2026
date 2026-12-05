# Feature Lab: pp_dot_fa_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.02556 | 0.0160 |
| 2 | `ma_cross_context__bb_width_rank_200` | 0.01278 | 0.0254 |
| 3 | `ma_cross_context__di_minus` | 0.01140 | 0.0203 |
| 4 | `ma_cross_context__bb_pos_20` | 0.00632 | 0.0151 |
| 5 | `ma_cross_context__cusum_fill_neg_f` | 0.00621 | 0.0121 |
| 6 | `ma_cross_context__cusum_net_f` | 0.00589 | 0.0084 |
| 7 | `ma_cross_context__dist_high_w2` | 0.00483 | 0.0009 |
| 8 | `ma_cross_context__dist_low_w2` | 0.00470 | 0.0124 |
| 9 | `ma_cross_context__vol_x_adx` | 0.00455 | 0.0056 |
| 10 | `ma_geometry_ext__px_vs_xlong` | 0.00357 | 0.0072 |
| 11 | `ma_cross_context__parkinson_20` | 0.00329 | 0.0151 |
| 12 | `ma_cross_context__bb_width_20` | 0.00327 | 0.0155 |
| 13 | `ma_geometry__approach_gap` | 0.00327 | 0.0128 |
| 14 | `ma_geometry_ext__dist_reg_r2_10` | 0.00292 | 0.0046 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 6.53 ⚠️ |
| `ma_geometry_ext__px_vs_xlong` | 6.32 ⚠️ |
| `ma_cross_context__parkinson_20` | 4.64 ✅ |
| `ma_cross_context__bb_width_rank_200` | 4.27 ✅ |
| `ma_cross_context__bb_pos_20` | 4.05 ✅ |
| `ma_cross_context__vol_rank_200` | 3.68 ✅ |
| `ma_cross_context__cusum_net_f` | 2.99 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 2.89 ✅ |
| `ma_cross_context__di_minus` | 2.67 ✅ |
| `ma_cross_context__vol_x_adx` | 2.32 ✅ |
| `ma_cross_context__dist_high_w2` | 1.62 ✅ |
| `ma_cross_context__dist_low_w2` | 1.44 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.33 ✅ |
| `ma_geometry__approach_gap` | 1.21 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02556, top_mi=0.0254, max_vif=6.53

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

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_cross_context_di_minus](plots/joint_ma_cross_context_di_minus.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
