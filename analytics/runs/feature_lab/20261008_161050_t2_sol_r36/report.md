# Feature Lab: t2_sol_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 12, 'long': 48, 'kind': 'ema'}
**Pair:** `SOL/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **88**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__slope_long_r2_20` | 0.02274 | 0.0292 |
| 2 | `ma_cross_context__parkinson_20` | 0.01564 | 0.0500 |
| 3 | `ma_cross_context__cusum_bars_since_s` | 0.01118 | 0.0533 |
| 4 | `ma_geometry__dist_std_20` | 0.00928 | 0.0000 |
| 5 | `ma_geometry__body` | 0.00926 | 0.0732 |
| 6 | `ma_geometry__bar_range` | 0.00902 | 0.0000 |
| 7 | `ma_geometry__lower_wick` | 0.00649 | 0.0000 |
| 8 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00382 | 0.0440 |
| 9 | `ma_cross_context__adx_change_1` | 0.00305 | 0.0127 |
| 10 | `ma_cross_context__di_agree_dir` | 0.00291 | 0.0182 |
| 11 | `ma_geometry__prev_state_len` | 0.00258 | 0.0000 |
| 12 | `ma_cross_context__range_w1` | 0.00205 | 0.0532 |
| 13 | `ma_cross_context__cusum_fill_pos_f` | 0.00189 | 0.0060 |
| 14 | `ma_geometry__n_cross_50` | 0.00038 | 0.0243 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__prev_state_len` | 3.53 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 2.34 ✅ |
| `ma_geometry__n_cross_50` | 2.06 ✅ |
| `ma_cross_context__adx_change_1` | 2.03 ✅ |
| `ma_geometry__bar_range` | 2.01 ✅ |
| `ma_geometry__lower_wick` | 1.50 ✅ |
| `ma_geometry__dist_std_20` | 1.50 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.32 ✅ |
| `ma_geometry__body` | 1.32 ✅ |
| `ma_cross_context__di_agree_dir` | 1.30 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.26 ✅ |
| `ma_cross_context__range_w1` | 1.23 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.22 ✅ |
| `ma_cross_context__parkinson_20` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02274, top_mi=0.0732, max_vif=3.53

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

![joint_ma_cross_context_cusum_bars_since_s](plots/joint_ma_cross_context_cusum_bars_since_s.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
