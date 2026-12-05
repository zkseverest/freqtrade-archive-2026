# Feature Lab: pp_dot_fa_mfe24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__parkinson_20` | 0.01984 | 0.0339 |
| 2 | `ma_cross_context__di_agree_dir` | 0.00878 | 0.0062 |
| 3 | `ma_geometry_ext__dist_reg_r2_10` | 0.00564 | 0.0249 |
| 4 | `ma_geometry_ext__slope_short_std_20` | 0.00491 | 0.0119 |
| 5 | `ma_cross_context__adx_28` | 0.00410 | 0.0276 |
| 6 | `ma_geometry__lower_wick` | 0.00379 | 0.0355 |
| 7 | `ma_cross_context__bars_since_low_w1` | 0.00284 | 0.0233 |
| 8 | `ma_cross_context__adx_fast_slow` | 0.00227 | 0.0035 |
| 9 | `ma_geometry_ext__bars_to_cross_est` | 0.00227 | 0.0128 |
| 10 | `ma_cross_context__cusum_align_f_s` | 0.00191 | 0.0201 |
| 11 | `ma_geometry_ext__dist_reg_slope_10` | 0.00167 | 0.0272 |
| 12 | `ma_geometry__n_cross_50` | 0.00136 | 0.0107 |
| 13 | `ma_geometry_ext__atr_vs_dist` | 0.00127 | 0.0099 |
| 14 | `ma_geometry__slope_agree` | 0.00115 | 0.0095 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__atr_vs_dist` | 1.99 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.90 ✅ |
| `ma_cross_context__adx_28` | 1.47 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.42 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.39 ✅ |
| `ma_cross_context__di_agree_dir` | 1.36 ✅ |
| `ma_geometry_ext__dist_reg_slope_10` | 1.35 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.21 ✅ |
| `ma_geometry__n_cross_50` | 1.17 ✅ |
| `ma_geometry__slope_agree` | 1.16 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.13 ✅ |
| `ma_cross_context__parkinson_20` | 1.09 ✅ |
| `ma_geometry__lower_wick` | 1.06 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01984, top_mi=0.0355, max_vif=1.99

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

![joint_ma_cross_context_di_agree_dir](plots/joint_ma_cross_context_di_agree_dir.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_ext_dist_reg_r2_10](plots/joint_ma_geometry_ext_dist_reg_r2_10.png)
