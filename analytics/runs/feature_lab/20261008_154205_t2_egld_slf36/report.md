# Feature Lab: t2_egld_slf36

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `EGLD/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry_ext__curv_short_5` | 0.02482 | 0.0065 |
| 2 | `ma_geometry__slope_short_r2_10` | 0.01205 | 0.0179 |
| 3 | `ma_cross_context__bb_width_20` | 0.01066 | 0.0321 |
| 4 | `ma_geometry__close_pos_in_bar` | 0.00885 | 0.0142 |
| 5 | `ma_cross_context__pos_in_m1` | 0.00879 | 0.0059 |
| 6 | `ma_cross_context__adx_14` | 0.00790 | 0.0341 |
| 7 | `ma_geometry__slope_long_5` | 0.00711 | 0.0064 |
| 8 | `ma_cross_context__gap_low_w1_m1` | 0.00658 | 0.0272 |
| 9 | `ma_cross_context__cusum_align_f_s` | 0.00559 | 0.0120 |
| 10 | `ma_geometry__dist_std_20` | 0.00528 | 0.0089 |
| 11 | `ma_geometry_ext__slope_rank_short_100` | 0.00469 | 0.0260 |
| 12 | `ma_cross_context__cusum_fill_pos_s` | 0.00408 | 0.0422 |
| 13 | `ma_geometry__slope_short_10` | 0.00279 | 0.0046 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__slope_rank_short_100` | 7.61 ⚠️ |
| `ma_geometry_ext__curv_short_5` | 5.01 ⚠️ |
| `ma_geometry__slope_short_10` | 2.95 ✅ |
| `ma_cross_context__pos_in_m1` | 2.24 ✅ |
| `ma_geometry__slope_long_5` | 2.20 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 2.01 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.83 ✅ |
| `ma_geometry__dist_std_20` | 1.48 ✅ |
| `ma_cross_context__adx_14` | 1.41 ✅ |
| `ma_cross_context__bb_width_20` | 1.28 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.18 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.11 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.02482, top_mi=0.0422, max_vif=7.61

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

![joint_ma_geometry_ext_curv_short_5](plots/joint_ma_geometry_ext_curv_short_5.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
