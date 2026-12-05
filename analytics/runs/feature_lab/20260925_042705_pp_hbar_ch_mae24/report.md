# Feature Lab: pp_hbar_ch_mae24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 20, 'long': 100, 'kind': 'ema'}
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
| 1 | `ma_geometry__body_to_range` | 0.02526 | 0.0000 |
| 2 | `ma_geometry__body` | 0.01593 | 0.0000 |
| 3 | `ma_cross_context__vol_x_adx` | 0.01588 | 0.0002 |
| 4 | `ma_geometry_ext__dist_curv_10` | 0.01522 | 0.0000 |
| 5 | `ma_cross_context__atr_ratio_7_28` | 0.01354 | 0.0307 |
| 6 | `ma_cross_context__pos_in_m1` | 0.00979 | 0.0205 |
| 7 | `ma_cross_context__adx_rank_200` | 0.00809 | 0.0231 |
| 8 | `ma_geometry_ext__xlong_slope_20` | 0.00463 | 0.0003 |
| 9 | `ma_geometry_ext__bars_to_cross_est` | 0.00408 | 0.0211 |
| 10 | `ma_geometry__dist_lag1` | 0.00368 | 0.0061 |
| 11 | `ma_cross_context__parkinson_20` | 0.00280 | 0.0153 |
| 12 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00225 | 0.0070 |
| 13 | `ma_geometry__dist_max_20` | 0.00215 | 0.0000 |
| 14 | `ma_cross_context__cusum_net_s` | 0.00125 | 0.0452 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag1` | 3.75 ✅ |
| `ma_geometry_ext__dist_curv_10` | 3.09 ✅ |
| `ma_cross_context__vol_x_adx` | 2.80 ✅ |
| `ma_geometry__dist_max_20` | 2.69 ✅ |
| `ma_cross_context__adx_rank_200` | 2.59 ✅ |
| `ma_cross_context__cusum_net_s` | 1.88 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 1.87 ✅ |
| `ma_cross_context__pos_in_m1` | 1.79 ✅ |
| `ma_geometry__body` | 1.72 ✅ |
| `ma_cross_context__parkinson_20` | 1.38 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.37 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.35 ✅ |
| `ma_geometry__body_to_range` | 1.10 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02526, top_mi=0.0452, max_vif=3.75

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

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)
