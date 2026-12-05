# Feature Lab: pp_band_fa_mae24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__dist_low_w2` | 0.01894 | 0.0063 |
| 2 | `ma_geometry__slope_long_r2_20` | 0.01040 | 0.0488 |
| 3 | `ma_geometry_ext__mid_vs_long` | 0.00627 | 0.0117 |
| 4 | `ma_geometry_ext__dist_reg_r2_10` | 0.00596 | 0.0434 |
| 5 | `ma_cross_context__cusum_fill_pos_f` | 0.00496 | 0.0098 |
| 6 | `ma_geometry__slope_agree` | 0.00441 | 0.0084 |
| 7 | `ma_cross_context__pos_in_w1` | 0.00412 | 0.0132 |
| 8 | `ma_cross_context__parkinson_20` | 0.00343 | 0.0133 |
| 9 | `ma_geometry_ext__ma_long_env_pos` | 0.00314 | 0.0153 |
| 10 | `ma_geometry_ext__ribbon_order` | 0.00254 | 0.0173 |
| 11 | `ma_geometry__bar_range` | 0.00243 | 0.0383 |
| 12 | `ma_geometry__n_cross_50` | 0.00153 | 0.0227 |
| 13 | `ma_geometry__efficiency_20` | 0.00151 | 0.0099 |
| 14 | `ma_cross_context__bb_width_20` | 0.00130 | 0.0097 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w1` | 3.99 ✅ |
| `ma_cross_context__bb_width_20` | 2.95 ✅ |
| `ma_cross_context__parkinson_20` | 2.78 ✅ |
| `ma_geometry_ext__ma_long_env_pos` | 2.40 ✅ |
| `ma_geometry_ext__ribbon_order` | 2.20 ✅ |
| `ma_cross_context__dist_low_w2` | 1.61 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.43 ✅ |
| `ma_geometry__slope_agree` | 1.30 ✅ |
| `ma_geometry_ext__mid_vs_long` | 1.19 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.18 ✅ |
| `ma_geometry__efficiency_20` | 1.18 ✅ |
| `ma_geometry__n_cross_50` | 1.16 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.12 ✅ |
| `ma_geometry__bar_range` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01894, top_mi=0.0488, max_vif=3.99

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

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_geometry_ext_mid_vs_long](plots/joint_ma_geometry_ext_mid_vs_long.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
