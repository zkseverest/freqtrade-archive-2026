# Feature Lab: pp_hbar_ch_fe24

**Target:** `ma_cross_path` {'horizon': 24, 'mode': 'fwd_eff', 'short': 20, 'long': 100, 'kind': 'ema'}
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
| 1 | `ma_cross_context__parkinson_20` | 0.04535 | 0.0993 |
| 2 | `ma_geometry__slope_long_r2_20` | 0.01554 | 0.0000 |
| 3 | `ma_cross_context__cusum_align_f_s` | 0.01144 | 0.0018 |
| 4 | `ma_cross_context__expansion_age` | 0.00855 | 0.0358 |
| 5 | `ma_geometry__upper_wick` | 0.00828 | 0.0288 |
| 6 | `ma_geometry__slope_long_20` | 0.00794 | 0.0000 |
| 7 | `ma_geometry__n_cross_50` | 0.00692 | 0.0000 |
| 8 | `ma_cross_context__cusum_bars_since_s` | 0.00657 | 0.0190 |
| 9 | `ma_cross_context__rvol_ratio_10_50` | 0.00516 | 0.0000 |
| 10 | `ma_cross_context__cusum_net_s` | 0.00489 | 0.0084 |
| 11 | `ma_cross_context__pos_in_m1` | 0.00365 | 0.0130 |
| 12 | `ma_cross_context__vol_x_adx` | 0.00248 | 0.0631 |
| 13 | `ma_cross_context__di_minus` | 0.00235 | 0.0432 |
| 14 | `ma_geometry__prev_state_len` | 0.00138 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__prev_state_len` | 2.95 ✅ |
| `ma_geometry__n_cross_50` | 2.75 ✅ |
| `ma_cross_context__di_minus` | 2.20 ✅ |
| `ma_cross_context__vol_x_adx` | 1.70 ✅ |
| `ma_cross_context__cusum_net_s` | 1.69 ✅ |
| `ma_geometry__slope_long_20` | 1.57 ✅ |
| `ma_cross_context__pos_in_m1` | 1.43 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.36 ✅ |
| `ma_cross_context__parkinson_20` | 1.35 ✅ |
| `ma_cross_context__expansion_age` | 1.27 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.18 ✅ |
| `ma_geometry__upper_wick` | 1.16 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.15 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04535, top_mi=0.0993, max_vif=2.95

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

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
