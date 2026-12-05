# Feature Lab: zec2h_e520_own

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 3.0, 'tp_mult': 6.0, 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `ZEC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **22**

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
| 15 | `ma_geometry__slope_short_r2_10` | 0.00186 | 0.0145 |
| 16 | `ma_cross_context__bb_width_20` | 0.00176 | 0.2500 |
| 17 | `ma_cross_context__pos_in_w1` | 0.00169 | 0.0042 |
| 18 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00163 | 0.0575 |
| 19 | `ma_geometry__n_cross_100` | 0.00137 | 0.0093 |
| 20 | `ma_geometry__approach_gap` | 0.00103 | 0.0277 |
| 21 | `ma_cross_context__cusum_last_sign_s` | 0.00030 | 0.0228 |
| 22 | `ma_cross_context__adx_change_1` | 0.00012 | 0.0518 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__adx_14` | 3.08 ✅ |
| `ma_cross_context__vol_x_adx` | 2.86 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 2.53 ✅ |
| `ma_geometry__slope_short_r2_10` | 2.41 ✅ |
| `ma_cross_context__adx_slope_5` | 2.28 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.26 ✅ |
| `ma_cross_context__range_m1_over_w1` | 2.19 ✅ |
| `ma_geometry__approach_gap` | 2.09 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 2.08 ✅ |
| `ma_cross_context__atr_change_10` | 2.01 ✅ |
| `ma_cross_context__adx_change_1` | 1.90 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.89 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.62 ✅ |
| `ma_cross_context__bb_width_20` | 1.56 ✅ |
| `ma_cross_context__expansion_age` | 1.51 ✅ |
| `ma_geometry__slope_short_streak` | 1.48 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.41 ✅ |
| `ma_cross_context__cusum_last_sign_s` | 1.37 ✅ |
| `ma_cross_context__squeeze_age` | 1.29 ✅ |
| `ma_cross_context__pos_in_w1` | 1.23 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.19 ✅ |
| `ma_geometry__n_cross_100` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=22, top_perm=0.01728, top_mi=0.2500, max_vif=3.08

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
