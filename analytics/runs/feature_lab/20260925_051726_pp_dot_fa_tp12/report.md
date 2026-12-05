# Feature Lab: pp_dot_fa_tp12

**Target:** `ma_cross_outcome` {'horizon': 12, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__vol_x_adx` | 0.01512 | 0.0044 |
| 2 | `ma_cross_context__cusum_fill_neg_s` | 0.01335 | 0.0032 |
| 3 | `ma_cross_context__rvol_ratio_10_50` | 0.01021 | 0.0007 |
| 4 | `ma_geometry__dist_z_50` | 0.01008 | 0.0026 |
| 5 | `ma_cross_context__dist_high_w2` | 0.00949 | 0.0133 |
| 6 | `ma_cross_context__pos_in_w2` | 0.00847 | 0.0025 |
| 7 | `ma_geometry_ext__dist_reg_slope_10` | 0.00844 | 0.0077 |
| 8 | `ma_cross_context__adx_fast_slow` | 0.00821 | 0.0146 |
| 9 | `ma_cross_context__bb_width_rank_200` | 0.00809 | 0.0190 |
| 10 | `ma_geometry__slope_short_r2_10` | 0.00790 | 0.0126 |
| 11 | `ma_cross_context__pos_in_m1` | 0.00639 | 0.0085 |
| 12 | `ma_cross_context__atr_change_10` | 0.00597 | 0.0039 |
| 13 | `ma_geometry__dist_lag3` | 0.00560 | 0.0053 |
| 14 | `ma_cross_context__adx_14` | 0.00506 | 0.0012 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w2` | 5.07 ⚠️ |
| `ma_cross_context__dist_high_w2` | 4.11 ✅ |
| `ma_cross_context__vol_x_adx` | 3.49 ✅ |
| `ma_cross_context__adx_14` | 3.02 ✅ |
| `ma_cross_context__pos_in_m1` | 3.01 ✅ |
| `ma_geometry__dist_z_50` | 2.54 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.11 ✅ |
| `ma_cross_context__atr_change_10` | 2.04 ✅ |
| `ma_geometry__dist_lag3` | 1.89 ✅ |
| `ma_geometry_ext__dist_reg_slope_10` | 1.79 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.68 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.51 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.37 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01512, top_mi=0.0190, max_vif=5.07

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

![joint_ma_cross_context_cusum_fill_neg_s](plots/joint_ma_cross_context_cusum_fill_neg_s.png)

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)
