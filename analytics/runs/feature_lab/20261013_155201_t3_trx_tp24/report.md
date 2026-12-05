# Feature Lab: t3_trx_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `TRX/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **97**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_low_w2` | 0.01638 | 0.0157 |
| 2 | `ma_cross_context__bb_width_20` | 0.01355 | 0.0033 |
| 3 | `ma_geometry_ext__dist_curv_10` | 0.01174 | 0.0121 |
| 4 | `ma_cross_context__dist_high_w1` | 0.01129 | 0.0084 |
| 5 | `ma_geometry_ext__px_vs_mid` | 0.00979 | 0.0055 |
| 6 | `ma_geometry_ext__ribbon_width` | 0.00944 | 0.0142 |
| 7 | `ma_cross_context__di_minus` | 0.00912 | 0.0234 |
| 8 | `ma_cross_context__vol_x_adx` | 0.00789 | 0.0050 |
| 9 | `ma_cross_context__pos_in_m1` | 0.00678 | 0.0174 |
| 10 | `ma_geometry__body` | 0.00549 | 0.0112 |
| 11 | `ma_geometry__slope_long_20` | 0.00523 | 0.0068 |
| 12 | `ma_cross_context__cusum_align_f_s` | 0.00508 | 0.0331 |
| 13 | `ma_geometry__approach_gap` | 0.00504 | 0.0081 |
| 14 | `ma_geometry__dist_acc` | 0.00450 | 0.0074 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 9.34 ⚠️ |
| `ma_geometry_ext__dist_curv_10` | 4.25 ✅ |
| `ma_geometry__body` | 3.81 ✅ |
| `ma_geometry__slope_long_20` | 3.45 ✅ |
| `ma_cross_context__dist_high_w1` | 2.77 ✅ |
| `ma_geometry__dist_acc` | 2.42 ✅ |
| `ma_cross_context__di_minus` | 2.39 ✅ |
| `ma_cross_context__dist_low_w2` | 1.96 ✅ |
| `ma_cross_context__pos_in_m1` | 1.75 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.63 ✅ |
| `ma_cross_context__vol_x_adx` | 1.55 ✅ |
| `ma_cross_context__bb_width_20` | 1.27 ✅ |
| `ma_geometry__approach_gap` | 1.08 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01638, top_mi=0.0331, max_vif=9.34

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

![joint_ma_geometry_ext_dist_curv_10](plots/joint_ma_geometry_ext_dist_curv_10.png)
