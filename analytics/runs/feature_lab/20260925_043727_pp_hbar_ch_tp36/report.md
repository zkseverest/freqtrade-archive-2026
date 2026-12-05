# Feature Lab: pp_hbar_ch_tp36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **126**
- After correlation prune: **86**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.03179 | 0.0560 |
| 2 | `ma_geometry__close_pos_in_bar` | 0.01969 | 0.0484 |
| 3 | `ma_cross_context__cusum_align_f_s` | 0.01873 | 0.0917 |
| 4 | `ma_geometry__n_cross_100` | 0.01398 | 0.0507 |
| 5 | `ma_cross_context__dist_high_w1` | 0.01353 | 0.0344 |
| 6 | `ma_cross_context__cusum_fill_neg_s` | 0.01323 | 0.0307 |
| 7 | `ma_geometry__lower_wick` | 0.01217 | 0.0000 |
| 8 | `ma_geometry_ext__slope_short_std_20` | 0.00799 | 0.0076 |
| 9 | `ma_cross_context__di_minus` | 0.00738 | 0.0190 |
| 10 | `ma_geometry__prev_state_len` | 0.00576 | 0.0295 |
| 11 | `ma_geometry__bar_range` | 0.00502 | 0.0000 |
| 12 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00418 | 0.0890 |
| 13 | `ma_geometry__dist` | 0.00298 | 0.0604 |
| 14 | `ma_geometry__slope_long_10` | 0.00286 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_high_w1` | 3.58 ✅ |
| `ma_cross_context__di_minus` | 3.47 ✅ |
| `ma_geometry__dist` | 3.13 ✅ |
| `ma_geometry__slope_long_10` | 2.96 ✅ |
| `ma_geometry__prev_state_len` | 2.75 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 2.02 ✅ |
| `ma_geometry__n_cross_100` | 1.89 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.64 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.48 ✅ |
| `ma_geometry__bar_range` | 1.38 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.33 ✅ |
| `ma_geometry__lower_wick` | 1.32 ✅ |
| `ma_cross_context__parkinson_20` | 1.08 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03179, top_mi=0.0917, max_vif=3.58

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

![joint_ma_cross_context_cusum_align_f_s](plots/joint_ma_cross_context_cusum_align_f_s.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)
