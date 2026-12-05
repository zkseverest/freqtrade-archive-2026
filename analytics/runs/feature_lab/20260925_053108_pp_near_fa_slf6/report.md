# Feature Lab: pp_near_fa_slf6

**Target:** `ma_cross_stop_survival` {'horizon': 6, 'sl_mult': 1.5, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__dist_low_w2` | 0.01235 | 0.0018 |
| 2 | `ma_geometry__slope_short_r2_10` | 0.00924 | 0.0000 |
| 3 | `ma_cross_context__vol_rank_200` | 0.00654 | 0.0124 |
| 4 | `ma_cross_context__di_ratio` | 0.00559 | 0.0067 |
| 5 | `ma_geometry__lower_wick` | 0.00409 | 0.0000 |
| 6 | `ma_cross_context__adx_fast_slow` | 0.00377 | 0.0152 |
| 7 | `ma_geometry__dist_z_50` | 0.00330 | 0.0042 |
| 8 | `ma_geometry__slope_short_streak` | 0.00312 | 0.0000 |
| 9 | `ma_geometry__n_cross_100` | 0.00269 | 0.0037 |
| 10 | `ma_cross_context__parkinson_20` | 0.00253 | 0.0053 |
| 11 | `ma_geometry__efficiency_20` | 0.00252 | 0.0000 |
| 12 | `ma_cross_context__cusum_last_sign_f` | 0.00250 | 0.0191 |
| 13 | `ma_cross_context__atr_ratio_7_28` | 0.00237 | 0.0069 |
| 14 | `ma_cross_context__dist_low_m1` | 0.00186 | 0.0092 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_low_w2` | 2.78 ✅ |
| `ma_cross_context__dist_low_m1` | 2.02 ✅ |
| `ma_geometry__dist_z_50` | 1.90 ✅ |
| `ma_cross_context__vol_rank_200` | 1.76 ✅ |
| `ma_cross_context__di_ratio` | 1.74 ✅ |
| `ma_cross_context__parkinson_20` | 1.49 ✅ |
| `ma_cross_context__cusum_last_sign_f` | 1.36 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.33 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.22 ✅ |
| `ma_geometry__lower_wick` | 1.21 ✅ |
| `ma_geometry__slope_short_streak` | 1.18 ✅ |
| `ma_geometry__efficiency_20` | 1.08 ✅ |
| `ma_geometry__n_cross_100` | 1.04 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01235, top_mi=0.0191, max_vif=2.78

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
