# Feature Lab: t2_egld_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.5, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `EGLD/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__adx_14` | 0.02100 | 0.0077 |
| 2 | `ma_geometry_ext__ribbon_width` | 0.01925 | 0.0121 |
| 3 | `ma_geometry__dist_std_20` | 0.00989 | 0.0131 |
| 4 | `ma_cross_context__cusum_fill_pos_s` | 0.00964 | 0.0557 |
| 5 | `ma_geometry__slope_short_r2_10` | 0.00935 | 0.0186 |
| 6 | `ma_geometry__prev_state_len` | 0.00746 | 0.0010 |
| 7 | `ma_cross_context__adx_rank_200` | 0.00697 | 0.0222 |
| 8 | `ma_cross_context__gap_low_w1_m1` | 0.00673 | 0.0224 |
| 9 | `ma_geometry__slope_short_10` | 0.00560 | 0.0473 |
| 10 | `ma_geometry__close_pos_in_bar` | 0.00466 | 0.0001 |
| 11 | `ma_cross_context__vol_rank_200` | 0.00399 | 0.1014 |
| 12 | `ma_cross_context__cusum_align_f_s` | 0.00294 | 0.0177 |
| 13 | `ma_cross_context__pos_in_m1` | 0.00238 | 0.0142 |
| 14 | `ma_geometry__n_cross_50` | 0.00190 | 0.0248 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__adx_14` | 3.69 ✅ |
| `ma_cross_context__adx_rank_200` | 2.83 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.49 ✅ |
| `ma_cross_context__pos_in_m1` | 2.14 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 2.10 ✅ |
| `ma_geometry__dist_std_20` | 1.93 ✅ |
| `ma_geometry__n_cross_50` | 1.88 ✅ |
| `ma_geometry__prev_state_len` | 1.81 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.51 ✅ |
| `ma_cross_context__vol_rank_200` | 1.38 ✅ |
| `ma_geometry__slope_short_10` | 1.32 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.17 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.17 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02100, top_mi=0.1014, max_vif=3.69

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

![joint_ma_cross_context_adx_14](plots/joint_ma_cross_context_adx_14.png)

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)
