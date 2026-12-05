# Feature Lab: t3_link_tp36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.0, 'tp_mult': 3.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 10, 'long': 40, 'kind': 'sma'}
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
| 1 | `ma_geometry__prev_state_len` | 0.01434 | 0.0111 |
| 2 | `ma_geometry_ext__ribbon_width` | 0.01359 | 0.0170 |
| 3 | `ma_cross_context__pos_in_w2` | 0.01183 | 0.0011 |
| 4 | `ma_geometry__dist_min_20` | 0.00959 | 0.0000 |
| 5 | `ma_cross_context__adx_14` | 0.00833 | 0.0084 |
| 6 | `ma_cross_context__gap_high_w1_m1` | 0.00779 | 0.0045 |
| 7 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00712 | 0.0354 |
| 8 | `ma_cross_context__pos_in_m1` | 0.00699 | 0.0133 |
| 9 | `ma_cross_context__rvol_ratio_10_50` | 0.00692 | 0.0046 |
| 10 | `ma_geometry_ext__curv_short_5` | 0.00692 | 0.0266 |
| 11 | `ma_geometry__upper_wick` | 0.00678 | 0.0046 |
| 12 | `ma_geometry__body` | 0.00523 | 0.0009 |
| 13 | `ma_cross_context__dist_low_w2` | 0.00493 | 0.0067 |
| 14 | `ma_geometry_ext__ma_long_env_pos` | 0.00473 | 0.0024 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w2` | 6.44 ⚠️ |
| `ma_cross_context__pos_in_m1` | 5.70 ⚠️ |
| `ma_geometry_ext__ma_long_env_pos` | 4.74 ✅ |
| `ma_cross_context__dist_low_w2` | 3.86 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 3.29 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.51 ✅ |
| `ma_geometry_ext__curv_short_5` | 2.48 ✅ |
| `ma_geometry__body` | 2.07 ✅ |
| `ma_geometry__dist_min_20` | 1.85 ✅ |
| `ma_cross_context__adx_14` | 1.65 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.39 ✅ |
| `ma_geometry__prev_state_len` | 1.23 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.10 ✅ |
| `ma_geometry__upper_wick` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01434, top_mi=0.0354, max_vif=6.44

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

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)

![joint_ma_geometry_prev_state_len](plots/joint_ma_geometry_prev_state_len.png)
