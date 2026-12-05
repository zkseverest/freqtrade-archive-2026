# Feature Lab: t3_bnb_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `BNB/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **REWORK**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **89**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_20` | 0.00453 | 0.0031 |
| 2 | `ma_geometry__dist_z_50` | 0.00419 | 0.0105 |
| 3 | `ma_cross_context__dist_low_w1` | 0.00389 | 0.0017 |
| 4 | `ma_geometry_ext__atr_vs_dist` | 0.00334 | 0.0014 |
| 5 | `ma_cross_context__cusum_fill_pos_s` | 0.00315 | 0.0262 |
| 6 | `ma_geometry__dist_max_20` | 0.00268 | 0.0000 |
| 7 | `ma_cross_context__break_w1_x_dir` | 0.00097 | 0.0189 |
| 8 | `ma_cross_context__dist_high_w2` | 0.00096 | 0.0113 |
| 9 | `ma_cross_context__vol_rank_200` | 0.00082 | 0.0536 |
| 10 | `ma_cross_context__dist_low_m1` | 0.00073 | 0.0006 |
| 11 | `ma_geometry__dist_std_20` | 0.00023 | 0.0000 |
| 12 | `ma_geometry_ext__ribbon_order` | 0.00022 | 0.0261 |
| 13 | `ma_cross_context__cusum_fill_neg_s` | 0.00019 | 0.0015 |
| 14 | `ma_cross_context__cusum_bars_since_f` | 0.00008 | 0.0197 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_z_50` | 3.34 ✅ |
| `ma_geometry__dist_max_20` | 2.53 ✅ |
| `ma_geometry_ext__ribbon_order` | 2.45 ✅ |
| `ma_cross_context__vol_rank_200` | 1.99 ✅ |
| `ma_cross_context__bb_width_20` | 1.95 ✅ |
| `ma_geometry__dist_std_20` | 1.86 ✅ |
| `ma_cross_context__dist_low_w1` | 1.82 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.69 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.68 ✅ |
| `ma_cross_context__dist_high_w2` | 1.67 ✅ |
| `ma_cross_context__dist_low_m1` | 1.56 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.36 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.32 ✅ |
| `ma_cross_context__break_w1_x_dir` | 1.25 ✅ |

## Decision

**REWORK** — final=14, top_perm=0.00453, top_mi=0.0536, max_vif=3.34

**Next steps:**
- Добавить группу фич (microstructure / regime / derivatives)
- Снизить corr_threshold до 0.90 для большего разнообразия
- Увеличить mi_top_n до 50
- Попробовать use_reduced=false (сырые фичи без PCA)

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

![joint_ma_cross_context_dist_low_w1](plots/joint_ma_cross_context_dist_low_w1.png)

![joint_ma_geometry_dist_z_50](plots/joint_ma_geometry_dist_z_50.png)
