# Feature Lab: pp_dot_fa_pct24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'pct', 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__adx_28` | 0.01999 | 0.0066 |
| 2 | `ma_cross_context__dist_high_w2` | 0.01423 | 0.0101 |
| 3 | `ma_cross_context__adx_fast_slow` | 0.01411 | 0.0669 |
| 4 | `ma_cross_context__vol_x_adx` | 0.01033 | 0.0456 |
| 5 | `ma_cross_context__dist_high_w1` | 0.00920 | 0.0107 |
| 6 | `ma_cross_context__cusum_fill_neg_s` | 0.00887 | 0.0465 |
| 7 | `ma_geometry__dist_pct` | 0.00848 | 0.0704 |
| 8 | `ma_geometry__dist_z_50` | 0.00756 | 0.0408 |
| 9 | `ma_geometry_ext__dist_reg_r2_10` | 0.00568 | 0.0502 |
| 10 | `ma_geometry__bar_range` | 0.00515 | 0.0501 |
| 11 | `ma_geometry__slope_long_r2_20` | 0.00511 | 0.0372 |
| 12 | `ma_geometry_ext__px_vs_mid` | 0.00439 | 0.0168 |
| 13 | `ma_cross_context__di_ratio` | 0.00399 | 0.0078 |
| 14 | `ma_cross_context__bb_width_20` | 0.00376 | 0.3749 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 4.73 ✅ |
| `ma_cross_context__dist_high_w2` | 3.48 ✅ |
| `ma_geometry__dist_pct` | 3.43 ✅ |
| `ma_cross_context__adx_28` | 3.30 ✅ |
| `ma_geometry__dist_z_50` | 3.20 ✅ |
| `ma_cross_context__vol_x_adx` | 2.76 ✅ |
| `ma_cross_context__dist_high_w1` | 2.58 ✅ |
| `ma_cross_context__di_ratio` | 2.55 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.98 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.69 ✅ |
| `ma_cross_context__bb_width_20` | 1.34 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.24 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.24 ✅ |
| `ma_geometry__bar_range` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01999, top_mi=0.3749, max_vif=4.73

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

![joint_ma_cross_context_adx_28](plots/joint_ma_cross_context_adx_28.png)

![joint_ma_cross_context_adx_fast_slow](plots/joint_ma_cross_context_adx_fast_slow.png)

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)
