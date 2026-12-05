# Feature Lab: pp_hbar_ch_mae8

**Target:** `ma_cross_quality` {'horizon': 8, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 20, 'long': 100, 'kind': 'ema'}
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
| 1 | `ma_cross_context__adx_slope_5` | 0.06492 | 0.0868 |
| 2 | `ma_cross_context__cusum_net_s` | 0.04583 | 0.0616 |
| 3 | `ma_cross_context__cusum_fill_pos_f` | 0.03473 | 0.0117 |
| 4 | `ma_cross_context__vol_x_adx` | 0.02932 | 0.1042 |
| 5 | `ma_cross_context__adx_28` | 0.01810 | 0.0000 |
| 6 | `ma_geometry_ext__dist_curv_10` | 0.01288 | 0.0350 |
| 7 | `ma_geometry_ext__px_vs_xlong` | 0.01133 | 0.0701 |
| 8 | `ma_geometry__bar_range` | 0.01062 | 0.0000 |
| 9 | `ma_cross_context__pos_in_m1` | 0.00910 | 0.0052 |
| 10 | `ma_geometry__prev_state_len` | 0.00727 | 0.0042 |
| 11 | `ma_cross_context__cusum_fill_neg_s` | 0.00622 | 0.0388 |
| 12 | `ma_geometry__body_to_range` | 0.00607 | 0.0415 |
| 13 | `ma_geometry__dist_max_20` | 0.00521 | 0.0000 |
| 14 | `ma_cross_context__adx_rank_200` | 0.00409 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_net_s` | 4.67 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 3.68 ✅ |
| `ma_cross_context__adx_rank_200` | 2.75 ✅ |
| `ma_cross_context__vol_x_adx` | 2.73 ✅ |
| `ma_geometry_ext__dist_curv_10` | 2.64 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 2.46 ✅ |
| `ma_cross_context__pos_in_m1` | 1.85 ✅ |
| `ma_cross_context__adx_slope_5` | 1.72 ✅ |
| `ma_geometry__prev_state_len` | 1.60 ✅ |
| `ma_cross_context__adx_28` | 1.58 ✅ |
| `ma_geometry__dist_max_20` | 1.45 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.35 ✅ |
| `ma_geometry__bar_range` | 1.27 ✅ |
| `ma_geometry__body_to_range` | 1.20 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.06492, top_mi=0.1042, max_vif=4.67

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

![joint_ma_cross_context_adx_slope_5](plots/joint_ma_cross_context_adx_slope_5.png)

![joint_ma_cross_context_cusum_fill_pos_f](plots/joint_ma_cross_context_cusum_fill_pos_f.png)

![joint_ma_cross_context_cusum_net_s](plots/joint_ma_cross_context_cusum_net_s.png)
