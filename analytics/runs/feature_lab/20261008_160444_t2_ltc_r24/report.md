# Feature Lab: t2_ltc_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `LTC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__cusum_align_f_s` | 0.01044 | 0.0096 |
| 2 | `ma_geometry__slope_short_r2_10` | 0.00969 | 0.0100 |
| 3 | `ma_cross_context__pos_in_w1` | 0.00636 | 0.0707 |
| 4 | `ma_geometry__dist_std_20` | 0.00629 | 0.0075 |
| 5 | `ma_cross_context__rvol_ratio_10_50` | 0.00603 | 0.0380 |
| 6 | `ma_cross_context__parkinson_20` | 0.00517 | 0.3293 |
| 7 | `ma_cross_context__adx_14` | 0.00516 | 0.0631 |
| 8 | `ma_geometry__dist_pct_rank_200` | 0.00436 | 0.0207 |
| 9 | `ma_geometry__bar_range` | 0.00379 | 0.0000 |
| 10 | `ma_cross_context__dist_low_w1` | 0.00366 | 0.0288 |
| 11 | `ma_geometry_ext__px_vs_mid` | 0.00364 | 0.0313 |
| 12 | `ma_geometry__dist_max_20` | 0.00360 | 0.0097 |
| 13 | `ma_cross_context__cusum_bars_since_s` | 0.00330 | 0.0382 |
| 14 | `ma_geometry__prev_state_len` | 0.00278 | 0.0393 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w1` | 4.72 ✅ |
| `ma_geometry_ext__px_vs_mid` | 4.62 ✅ |
| `ma_cross_context__dist_low_w1` | 2.89 ✅ |
| `ma_geometry__dist_std_20` | 2.32 ✅ |
| `ma_geometry__dist_max_20` | 2.05 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.78 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.46 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.44 ✅ |
| `ma_cross_context__adx_14` | 1.37 ✅ |
| `ma_geometry__bar_range` | 1.29 ✅ |
| `ma_geometry__prev_state_len` | 1.23 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.22 ✅ |
| `ma_cross_context__parkinson_20` | 1.18 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01044, top_mi=0.3293, max_vif=4.72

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

![joint_ma_cross_context_pos_in_w1](plots/joint_ma_cross_context_pos_in_w1.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
