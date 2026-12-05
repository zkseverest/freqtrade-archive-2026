# Feature Lab: t3_link_r48

**Target:** `ma_cross_outcome` {'horizon': 48, 'sl_mult': 2.0, 'tp_mult': 3.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 40, 'kind': 'sma'}
**Pair:** `LINK/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **92**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__gap_high_w1_m1` | 0.01258 | 0.0534 |
| 2 | `ma_cross_context__pos_in_m1` | 0.01089 | 0.0034 |
| 3 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00845 | 0.0076 |
| 4 | `ma_cross_context__gap_low_w1_m1` | 0.00751 | 0.0373 |
| 5 | `ma_geometry_ext__curv_long_10` | 0.00679 | 0.0038 |
| 6 | `ma_geometry__efficiency_20` | 0.00659 | 0.0122 |
| 7 | `ma_geometry_ext__curv_short_5` | 0.00587 | 0.0025 |
| 8 | `ma_geometry__dist_z_50` | 0.00523 | 0.0189 |
| 9 | `ma_cross_context__adx_28` | 0.00501 | 0.0169 |
| 10 | `ma_geometry__prev_state_len` | 0.00482 | 0.0371 |
| 11 | `ma_cross_context__cusum_bars_since_s` | 0.00407 | 0.0530 |
| 12 | `ma_cross_context__cusum_net_f` | 0.00302 | 0.0015 |
| 13 | `ma_geometry_ext__ribbon_order` | 0.00171 | 0.0116 |
| 14 | `ma_cross_context__di_agree_dir` | 0.00149 | 0.0079 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_m1` | 6.14 ⚠️ |
| `ma_geometry__dist_z_50` | 3.76 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 3.20 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 2.69 ✅ |
| `ma_geometry_ext__ribbon_order` | 2.50 ✅ |
| `ma_geometry_ext__curv_long_10` | 2.20 ✅ |
| `ma_geometry_ext__curv_short_5` | 1.91 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.48 ✅ |
| `ma_cross_context__di_agree_dir` | 1.28 ✅ |
| `ma_geometry__efficiency_20` | 1.27 ✅ |
| `ma_cross_context__adx_28` | 1.20 ✅ |
| `ma_cross_context__cusum_net_f` | 1.14 ✅ |
| `ma_geometry__prev_state_len` | 1.13 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01258, top_mi=0.0534, max_vif=6.14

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

![joint_ma_cross_context_gap_high_w1_m1](plots/joint_ma_cross_context_gap_high_w1_m1.png)

![joint_ma_cross_context_pos_in_m1](plots/joint_ma_cross_context_pos_in_m1.png)

![joint_ma_geometry_ext_bars_since_px_cross_long](plots/joint_ma_geometry_ext_bars_since_px_cross_long.png)
