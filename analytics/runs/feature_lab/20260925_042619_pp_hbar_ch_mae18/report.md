# Feature Lab: pp_hbar_ch_mae18

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 20, 'long': 100, 'kind': 'ema'}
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
| 1 | `ma_cross_context__vol_x_adx` | 0.06766 | 0.0751 |
| 2 | `ma_cross_context__cusum_fill_neg_f` | 0.02976 | 0.0183 |
| 3 | `ma_geometry__body_to_range` | 0.01465 | 0.0000 |
| 4 | `ma_cross_context__cusum_fill_neg_s` | 0.01147 | 0.0506 |
| 5 | `ma_cross_context__cusum_net_s` | 0.01086 | 0.0407 |
| 6 | `ma_geometry__body` | 0.01052 | 0.0000 |
| 7 | `ma_geometry__close_pos_in_bar` | 0.00616 | 0.0000 |
| 8 | `ma_geometry__prev_state_len` | 0.00469 | 0.0187 |
| 9 | `ma_geometry_ext__dist_curv_10` | 0.00446 | 0.0335 |
| 10 | `ma_cross_context__adx_slope_5` | 0.00443 | 0.0000 |
| 11 | `ma_geometry__slope_short_r2_10` | 0.00396 | 0.0063 |
| 12 | `ma_cross_context__pos_in_m1` | 0.00373 | 0.0176 |
| 13 | `ma_cross_context__adx_rank_200` | 0.00267 | 0.0471 |
| 14 | `ma_geometry__approach_gap` | 0.00256 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_net_s` | 4.06 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 3.59 ✅ |
| `ma_cross_context__adx_rank_200` | 2.84 ✅ |
| `ma_geometry__body` | 2.83 ✅ |
| `ma_geometry_ext__dist_curv_10` | 2.42 ✅ |
| `ma_cross_context__vol_x_adx` | 2.32 ✅ |
| `ma_geometry__close_pos_in_bar` | 2.24 ✅ |
| `ma_geometry__prev_state_len` | 1.77 ✅ |
| `ma_cross_context__pos_in_m1` | 1.73 ✅ |
| `ma_cross_context__adx_slope_5` | 1.67 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.55 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.27 ✅ |
| `ma_geometry__approach_gap` | 1.22 ✅ |
| `ma_geometry__body_to_range` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.06766, top_mi=0.0751, max_vif=4.06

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

![joint_ma_cross_context_cusum_fill_neg_f](plots/joint_ma_cross_context_cusum_fill_neg_f.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)
