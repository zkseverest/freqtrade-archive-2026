# Feature Lab: pp_near_fa_r12

**Target:** `ma_cross_outcome` {'horizon': 12, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_geometry_ext__px_above_short_frac_20` | 0.01336 | 0.0430 |
| 2 | `ma_cross_context__dist_high_w1` | 0.00651 | 0.0324 |
| 3 | `ma_cross_context__dist_high_w2` | 0.00468 | 0.0162 |
| 4 | `ma_cross_context__rvol_ratio_10_50` | 0.00445 | 0.0074 |
| 5 | `ma_cross_context__atr_change_10` | 0.00375 | 0.0219 |
| 6 | `ma_cross_context__vol_rank_200` | 0.00344 | 0.1492 |
| 7 | `ma_geometry_ext__bars_to_cross_est` | 0.00265 | 0.0017 |
| 8 | `ma_cross_context__adx_28` | 0.00229 | 0.0259 |
| 9 | `ma_cross_context__cusum_bars_since_f` | 0.00193 | 0.0090 |
| 10 | `ma_cross_context__squeeze_age` | 0.00150 | 0.0212 |
| 11 | `ma_cross_context__cusum_bars_since_s` | 0.00144 | 0.0450 |
| 12 | `ma_geometry__close_pos_in_bar` | 0.00136 | 0.0081 |
| 13 | `ma_cross_context__pos_in_m1` | 0.00125 | 0.0704 |
| 14 | `ma_geometry_ext__px_above_long_frac_50` | 0.00049 | 0.0119 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_high_w2` | 3.78 ✅ |
| `ma_geometry_ext__px_above_long_frac_50` | 2.44 ✅ |
| `ma_cross_context__dist_high_w1` | 2.36 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.33 ✅ |
| `ma_cross_context__pos_in_m1` | 2.10 ✅ |
| `ma_cross_context__atr_change_10` | 1.99 ✅ |
| `ma_cross_context__vol_rank_200` | 1.90 ✅ |
| `ma_cross_context__adx_28` | 1.55 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.35 ✅ |
| `ma_cross_context__squeeze_age` | 1.30 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.28 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.16 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.14 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01336, top_mi=0.1492, max_vif=3.78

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

![joint_ma_cross_context_dist_high_w1](plots/joint_ma_cross_context_dist_high_w1.png)

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_geometry_ext_px_above_short_frac_20](plots/joint_ma_geometry_ext_px_above_short_frac_20.png)
