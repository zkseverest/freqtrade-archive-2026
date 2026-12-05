# Feature Lab: pp_hbar_ch_r36_w24

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **126**
- After correlation prune: **86**
- After MI top-N: **0**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__body` | 0.02212 | 0.0000 |
| 2 | `ma_geometry__close_pos_in_bar` | 0.01702 | 0.0000 |
| 3 | `ma_cross_context__dist_high_m1` | 0.01447 | 0.0000 |
| 4 | `ma_geometry_ext__dist_curv_10` | 0.01222 | 0.0000 |
| 5 | `ma_cross_context__adx_change_1` | 0.01036 | 0.0000 |
| 6 | `ma_cross_context__parkinson_20` | 0.01023 | 0.0000 |
| 7 | `ma_cross_context__bb_width_rank_200` | 0.00899 | 0.0000 |
| 8 | `ma_cross_context__expansion_age` | 0.00866 | 0.0000 |
| 9 | `ma_geometry_ext__xlong_slope_20` | 0.00521 | 0.0000 |
| 10 | `ma_cross_context__pos_in_m1` | 0.00505 | 0.0000 |
| 11 | `ma_geometry__dist_lag1` | 0.00413 | 0.0000 |
| 12 | `ma_geometry__dist_max_20` | 0.00376 | 0.0000 |
| 13 | `ma_cross_context__cusum_fill_pos_f` | 0.00325 | 0.0000 |
| 14 | `ma_geometry__lower_wick` | 0.00307 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__body` | 3.57 ✅ |
| `ma_geometry_ext__dist_curv_10` | 3.35 ✅ |
| `ma_geometry__dist_lag1` | 3.25 ✅ |
| `ma_cross_context__pos_in_m1` | 2.76 ✅ |
| `ma_geometry__close_pos_in_bar` | 2.74 ✅ |
| `ma_geometry__dist_max_20` | 2.10 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 1.97 ✅ |
| `ma_cross_context__dist_high_m1` | 1.88 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.72 ✅ |
| `ma_geometry__lower_wick` | 1.55 ✅ |
| `ma_cross_context__expansion_age` | 1.53 ✅ |
| `ma_cross_context__adx_change_1` | 1.39 ✅ |
| `ma_cross_context__parkinson_20` | 1.35 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.25 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02212, top_mi=0.0000, max_vif=3.57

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

### Permutation importance top-30
![Permutation importance top-30](plots/08_perm_top.png)

### VIF
![VIF](plots/10_vif.png)

### Features time series
![Features time series](plots/11_features_timeseries.png)

### Feature vs Target (hexbin)

![joint_ma_cross_context_dist_high_m1](plots/joint_ma_cross_context_dist_high_m1.png)

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)
