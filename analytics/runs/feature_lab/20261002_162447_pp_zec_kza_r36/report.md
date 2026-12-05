# Feature Lab: pp_zec_kza_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `ZEC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__rvol_ratio_10_50` | 0.01728 | 0.0277 |
| 2 | `ma_cross_context__atr_change_10` | 0.00981 | 0.0241 |
| 3 | `ma_cross_context__squeeze_age` | 0.00697 | 0.0217 |
| 4 | `ma_geometry_ext__dist_reg_r2_10` | 0.00586 | 0.0181 |
| 5 | `ma_cross_context__adx_fast_slow` | 0.00398 | 0.0286 |
| 6 | `ma_cross_context__gap_high_w1_m1` | 0.00385 | 0.0444 |
| 7 | `ma_cross_context__vol_x_adx` | 0.00343 | 0.0446 |
| 8 | `ma_cross_context__bars_since_high_w1` | 0.00318 | 0.0369 |
| 9 | `ma_geometry_ext__bars_to_cross_est` | 0.00317 | 0.0023 |
| 10 | `ma_cross_context__adx_14` | 0.00312 | 0.0276 |
| 11 | `ma_cross_context__adx_slope_5` | 0.00272 | 0.0138 |
| 12 | `ma_geometry__slope_short_streak` | 0.00260 | 0.0045 |
| 13 | `ma_cross_context__expansion_age` | 0.00246 | 0.0019 |
| 14 | `ma_cross_context__range_m1_over_w1` | 0.00229 | 0.0515 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_x_adx` | 2.74 ✅ |
| `ma_cross_context__adx_14` | 2.59 ✅ |
| `ma_cross_context__range_m1_over_w1` | 2.12 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.07 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.99 ✅ |
| `ma_cross_context__atr_change_10` | 1.96 ✅ |
| `ma_cross_context__adx_slope_5` | 1.87 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.49 ✅ |
| `ma_geometry__slope_short_streak` | 1.41 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.35 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.31 ✅ |
| `ma_cross_context__expansion_age` | 1.25 ✅ |
| `ma_cross_context__squeeze_age` | 1.22 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01728, top_mi=0.0515, max_vif=2.74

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

![joint_ma_cross_context_atr_change_10](plots/joint_ma_cross_context_atr_change_10.png)

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)

![joint_ma_cross_context_squeeze_age](plots/joint_ma_cross_context_squeeze_age.png)
