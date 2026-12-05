# Feature Lab: pp_near_fa_slf36

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 1.5, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry_ext__px_above_short_frac_20` | 0.00828 | 0.0108 |
| 2 | `ma_geometry__prev_state_len` | 0.00822 | 0.0000 |
| 3 | `ma_cross_context__adx_fast_slow` | 0.00766 | 0.0028 |
| 4 | `ma_cross_context__vol_rank_200` | 0.00659 | 0.0076 |
| 5 | `ma_geometry__bar_range` | 0.00578 | 0.0000 |
| 6 | `ma_cross_context__dist_high_w2` | 0.00474 | 0.0111 |
| 7 | `ma_geometry_ext__ribbon_width` | 0.00408 | 0.0119 |
| 8 | `ma_geometry__slope_long_r2_20` | 0.00379 | 0.0153 |
| 9 | `ma_geometry__close_pos_in_bar` | 0.00250 | 0.0098 |
| 10 | `ma_geometry__efficiency_20` | 0.00209 | 0.0000 |
| 11 | `ma_cross_context__cusum_align_f_s` | 0.00202 | 0.0140 |
| 12 | `ma_geometry__dist_z_50` | 0.00200 | 0.0000 |
| 13 | `ma_geometry_ext__px_above_long_frac_50` | 0.00137 | 0.0004 |
| 14 | `ma_geometry__slope_long_10` | 0.00128 | 0.0031 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_above_long_frac_50` | 5.85 ⚠️ |
| `ma_geometry__dist_z_50` | 4.94 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.61 ✅ |
| `ma_cross_context__dist_high_w2` | 2.42 ✅ |
| `ma_geometry__slope_long_10` | 2.29 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.66 ✅ |
| `ma_geometry__efficiency_20` | 1.63 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.48 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.45 ✅ |
| `ma_geometry__prev_state_len` | 1.33 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.24 ✅ |
| `ma_cross_context__vol_rank_200` | 1.24 ✅ |
| `ma_geometry__bar_range` | 1.09 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00828, top_mi=0.0153, max_vif=5.85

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

![joint_ma_cross_context_adx_fast_slow](plots/joint_ma_cross_context_adx_fast_slow.png)

![joint_ma_geometry_ext_px_above_short_frac_20](plots/joint_ma_geometry_ext_px_above_short_frac_20.png)

![joint_ma_geometry_prev_state_len](plots/joint_ma_geometry_prev_state_len.png)
