# Feature Lab: t3_xmr_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_geometry_ext__dist_curv_10` | 0.01504 | 0.0016 |
| 2 | `ma_geometry__body` | 0.01019 | 0.0103 |
| 3 | `ma_cross_context__bb_width_20` | 0.00930 | 0.0055 |
| 4 | `ma_cross_context__cusum_net_f` | 0.00749 | 0.0109 |
| 5 | `ma_cross_context__vol_x_adx` | 0.00745 | 0.0078 |
| 6 | `ma_cross_context__adx_change_1` | 0.00713 | 0.0029 |
| 7 | `ma_cross_context__dist_high_m1` | 0.00661 | 0.0156 |
| 8 | `ma_geometry__prev_state_len` | 0.00648 | 0.0000 |
| 9 | `ma_geometry__dist_lag5` | 0.00647 | 0.0000 |
| 10 | `ma_cross_context__dist_high_w1` | 0.00591 | 0.0039 |
| 11 | `ma_geometry__bar_range` | 0.00578 | 0.0000 |
| 12 | `ma_geometry_ext__px_above_long_frac_50` | 0.00483 | 0.0112 |
| 13 | `ma_cross_context__dist_high_w2` | 0.00428 | 0.0183 |
| 14 | `ma_cross_context__squeeze_age` | 0.00406 | 0.0007 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__dist_curv_10` | 3.47 ✅ |
| `ma_cross_context__dist_high_w2` | 3.40 ✅ |
| `ma_geometry__dist_lag5` | 3.11 ✅ |
| `ma_cross_context__dist_high_w1` | 2.80 ✅ |
| `ma_cross_context__dist_high_m1` | 1.90 ✅ |
| `ma_geometry_ext__px_above_long_frac_50` | 1.88 ✅ |
| `ma_geometry__body` | 1.55 ✅ |
| `ma_cross_context__adx_change_1` | 1.53 ✅ |
| `ma_cross_context__vol_x_adx` | 1.50 ✅ |
| `ma_cross_context__bb_width_20` | 1.37 ✅ |
| `ma_cross_context__cusum_net_f` | 1.32 ✅ |
| `ma_cross_context__squeeze_age` | 1.22 ✅ |
| `ma_geometry__prev_state_len` | 1.21 ✅ |
| `ma_geometry__bar_range` | 1.21 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01504, top_mi=0.0183, max_vif=3.47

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

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)

![joint_ma_geometry_ext_dist_curv_10](plots/joint_ma_geometry_ext_dist_curv_10.png)
