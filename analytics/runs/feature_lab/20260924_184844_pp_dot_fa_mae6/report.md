# Feature Lab: pp_dot_fa_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__dist_high_w2` | 0.02255 | 0.0143 |
| 2 | `ma_cross_context__squeeze_age` | 0.01426 | 0.0057 |
| 3 | `ma_cross_context__pos_in_w2` | 0.01106 | 0.0020 |
| 4 | `ma_cross_context__gap_low_w1_m1` | 0.00835 | 0.0165 |
| 5 | `ma_cross_context__parkinson_20` | 0.00659 | 0.0180 |
| 6 | `ma_geometry_ext__px_vs_xlong` | 0.00608 | 0.0000 |
| 7 | `ma_cross_context__cusum_flips_96` | 0.00529 | 0.0305 |
| 8 | `ma_geometry__lower_wick` | 0.00491 | 0.0110 |
| 9 | `ma_geometry__slope_long_20` | 0.00452 | 0.0308 |
| 10 | `ma_geometry_ext__dist_reg_r2_10` | 0.00423 | 0.0315 |
| 11 | `ma_geometry__dist_min_20` | 0.00355 | 0.0251 |
| 12 | `ma_geometry_ext__ribbon_order` | 0.00299 | 0.0082 |
| 13 | `ma_cross_context__adx_slope_5` | 0.00265 | 0.0245 |
| 14 | `ma_cross_context__dist_low_w1` | 0.00259 | 0.0307 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w2` | 6.31 ⚠️ |
| `ma_geometry__slope_long_20` | 5.80 ⚠️ |
| `ma_geometry__dist_min_20` | 4.43 ✅ |
| `ma_cross_context__dist_high_w2` | 3.97 ✅ |
| `ma_geometry_ext__ribbon_order` | 2.94 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 2.94 ✅ |
| `ma_cross_context__dist_low_w1` | 2.93 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.37 ✅ |
| `ma_cross_context__squeeze_age` | 1.24 ✅ |
| `ma_cross_context__parkinson_20` | 1.15 ✅ |
| `ma_cross_context__adx_slope_5` | 1.12 ✅ |
| `ma_geometry__lower_wick` | 1.12 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.10 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02255, top_mi=0.0315, max_vif=6.31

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

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_cross_context_pos_in_w2](plots/joint_ma_cross_context_pos_in_w2.png)

![joint_ma_cross_context_squeeze_age](plots/joint_ma_cross_context_squeeze_age.png)
