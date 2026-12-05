# Feature Lab: pp_hbar_fa_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__bb_width_20` | 0.02381 | 0.0161 |
| 2 | `ma_cross_context__parkinson_20` | 0.00796 | 0.0030 |
| 3 | `ma_cross_context__cusum_align_f_s` | 0.00690 | 0.0216 |
| 4 | `ma_cross_context__dist_high_w2` | 0.00537 | 0.0014 |
| 5 | `ma_cross_context__adx_fast_slow` | 0.00494 | 0.0144 |
| 6 | `ma_geometry_ext__dist_reg_slope_10` | 0.00465 | 0.0157 |
| 7 | `ma_cross_context__squeeze_age` | 0.00436 | 0.0331 |
| 8 | `ma_geometry__dist_min_20` | 0.00347 | 0.0129 |
| 9 | `ma_cross_context__pos_in_w1` | 0.00346 | 0.0067 |
| 10 | `ma_cross_context__range_w1` | 0.00290 | 0.0022 |
| 11 | `ma_geometry_ext__ribbon_width` | 0.00280 | 0.0071 |
| 12 | `ma_geometry__slope_long_r2_20` | 0.00210 | 0.0043 |
| 13 | `ma_geometry_ext__curv_long_10` | 0.00209 | 0.0019 |
| 14 | `ma_geometry__px_vs_long_pct` | 0.00161 | 0.0023 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 4.45 ✅ |
| `ma_cross_context__parkinson_20` | 3.78 ✅ |
| `ma_geometry__dist_min_20` | 3.22 ✅ |
| `ma_cross_context__pos_in_w1` | 3.09 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.72 ✅ |
| `ma_geometry_ext__dist_reg_slope_10` | 2.69 ✅ |
| `ma_cross_context__dist_high_w2` | 2.08 ✅ |
| `ma_geometry__px_vs_long_pct` | 2.00 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.73 ✅ |
| `ma_cross_context__range_w1` | 1.68 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.66 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.32 ✅ |
| `ma_cross_context__squeeze_age` | 1.25 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02381, top_mi=0.0331, max_vif=4.45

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

![joint_ma_cross_context_cusum_align_f_s](plots/joint_ma_cross_context_cusum_align_f_s.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)
