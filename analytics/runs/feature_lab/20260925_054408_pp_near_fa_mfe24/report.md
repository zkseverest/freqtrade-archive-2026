# Feature Lab: pp_near_fa_mfe24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__parkinson_20` | 0.01760 | 0.0207 |
| 2 | `ma_cross_context__adx_28` | 0.00945 | 0.0001 |
| 3 | `ma_geometry__slope_short_streak` | 0.00400 | 0.0157 |
| 4 | `ma_cross_context__atr_ratio_7_28` | 0.00351 | 0.0169 |
| 5 | `ma_geometry__body_to_range` | 0.00307 | 0.0000 |
| 6 | `ma_cross_context__adx_slope_5` | 0.00302 | 0.0458 |
| 7 | `ma_cross_context__adx_change_1` | 0.00237 | 0.0373 |
| 8 | `ma_cross_context__squeeze_age` | 0.00232 | 0.0068 |
| 9 | `ma_geometry_ext__px_above_short_frac_20` | 0.00177 | 0.0060 |
| 10 | `ma_geometry_ext__dist_reg_r2_10` | 0.00174 | 0.0053 |
| 11 | `ma_cross_context__rvol_ratio_10_50` | 0.00136 | 0.0014 |
| 12 | `ma_cross_context__bb_width_20` | 0.00123 | 0.0442 |
| 13 | `ma_cross_context__vol_x_adx` | 0.00116 | 0.0044 |
| 14 | `ma_cross_context__gap_low_w1_m1` | 0.00107 | 0.0094 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 3.25 ✅ |
| `ma_cross_context__parkinson_20` | 2.92 ✅ |
| `ma_cross_context__vol_x_adx` | 2.16 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.08 ✅ |
| `ma_cross_context__adx_28` | 2.02 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.82 ✅ |
| `ma_cross_context__adx_slope_5` | 1.40 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.33 ✅ |
| `ma_cross_context__adx_change_1` | 1.33 ✅ |
| `ma_cross_context__squeeze_age` | 1.19 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.13 ✅ |
| `ma_geometry__slope_short_streak` | 1.12 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.11 ✅ |
| `ma_geometry__body_to_range` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01760, top_mi=0.0458, max_vif=3.25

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_slope_short_streak](plots/joint_ma_geometry_slope_short_streak.png)
