# Feature Lab: pp_near_ch_fe24

**Target:** `ma_cross_path` {'horizon': 24, 'mode': 'fwd_eff', 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__slope_short_r2_10` | 0.02383 | 0.0434 |
| 2 | `ma_geometry__body` | 0.01354 | 0.0245 |
| 3 | `ma_cross_context__adx_28` | 0.00828 | 0.0536 |
| 4 | `ma_cross_context__atr_change_10` | 0.00608 | 0.0146 |
| 5 | `ma_geometry__slope_short_streak` | 0.00601 | 0.0000 |
| 6 | `ma_cross_context__rvol_ratio_10_50` | 0.00558 | 0.0000 |
| 7 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00529 | 0.0000 |
| 8 | `ma_cross_context__cusum_fill_pos_f` | 0.00506 | 0.0066 |
| 9 | `ma_cross_context__range_w1` | 0.00474 | 0.0031 |
| 10 | `ma_cross_context__cusum_fill_neg_s` | 0.00236 | 0.0043 |
| 11 | `ma_geometry__bar_range` | 0.00198 | 0.0375 |
| 12 | `ma_cross_context__cusum_bars_since_s` | 0.00173 | 0.0026 |
| 13 | `ma_geometry__slope_agree` | 0.00059 | 0.0000 |
| 14 | `ma_cross_context__cusum_dir_agree` | 0.00028 | 0.0001 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__rvol_ratio_10_50` | 2.57 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 2.18 ✅ |
| `ma_cross_context__atr_change_10` | 1.99 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.91 ✅ |
| `ma_cross_context__range_w1` | 1.61 ✅ |
| `ma_geometry__bar_range` | 1.51 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.48 ✅ |
| `ma_geometry__body` | 1.39 ✅ |
| `ma_geometry__slope_short_streak` | 1.36 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.30 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.25 ✅ |
| `ma_cross_context__cusum_dir_agree` | 1.24 ✅ |
| `ma_cross_context__adx_28` | 1.14 ✅ |
| `ma_geometry__slope_agree` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02383, top_mi=0.0536, max_vif=2.57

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

![joint_ma_cross_context_adx_28](plots/joint_ma_cross_context_adx_28.png)

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
