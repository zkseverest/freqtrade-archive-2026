# Feature Lab: t3_xmr_mae36

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `XMR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__vol_rank_200` | 0.02380 | 0.0374 |
| 2 | `ma_geometry__body` | 0.01210 | 0.0000 |
| 3 | `ma_geometry__dist_acc` | 0.01034 | 0.0000 |
| 4 | `ma_cross_context__dist_low_w2` | 0.01018 | 0.0006 |
| 5 | `ma_cross_context__range_w1` | 0.01009 | 0.0306 |
| 6 | `ma_cross_context__rvol_ratio_10_50` | 0.00910 | 0.0202 |
| 7 | `ma_cross_context__adx_change_1` | 0.00881 | 0.0054 |
| 8 | `ma_cross_context__bb_width_rank_200` | 0.00737 | 0.0128 |
| 9 | `ma_geometry_ext__dist_reg_slope_10` | 0.00648 | 0.0103 |
| 10 | `ma_cross_context__dist_high_w1` | 0.00530 | 0.0293 |
| 11 | `ma_cross_context__adx_28` | 0.00490 | 0.0213 |
| 12 | `ma_geometry__dist_std_20` | 0.00487 | 0.0224 |
| 13 | `ma_cross_context__pos_in_m1` | 0.00422 | 0.0262 |
| 14 | `ma_cross_context__cusum_fill_neg_f` | 0.00420 | 0.0112 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_high_w1` | 4.29 ✅ |
| `ma_cross_context__range_w1` | 3.83 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.63 ✅ |
| `ma_geometry__body` | 2.55 ✅ |
| `ma_cross_context__vol_rank_200` | 2.53 ✅ |
| `ma_cross_context__dist_low_w2` | 2.43 ✅ |
| `ma_geometry__dist_acc` | 2.12 ✅ |
| `ma_cross_context__adx_28` | 1.77 ✅ |
| `ma_geometry__dist_std_20` | 1.69 ✅ |
| `ma_cross_context__pos_in_m1` | 1.68 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.55 ✅ |
| `ma_geometry_ext__dist_reg_slope_10` | 1.31 ✅ |
| `ma_cross_context__adx_change_1` | 1.23 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.21 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02380, top_mi=0.0374, max_vif=4.29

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)

![joint_ma_geometry_dist_acc](plots/joint_ma_geometry_dist_acc.png)
