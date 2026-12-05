# Feature Lab: t2_sol_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 12, 'long': 48, 'kind': 'ema'}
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
| 1 | `ma_geometry__dist_pct_rank_200` | 0.02306 | 0.0293 |
| 2 | `ma_geometry__slope_short_r2_10` | 0.01457 | 0.0000 |
| 3 | `ma_geometry_ext__ribbon_width` | 0.01197 | 0.0371 |
| 4 | `ma_geometry__bar_range` | 0.01158 | 0.0000 |
| 5 | `ma_cross_context__vol_x_adx` | 0.00789 | 0.0186 |
| 6 | `ma_cross_context__rvol_ratio_10_50` | 0.00615 | 0.0470 |
| 7 | `ma_cross_context__di_minus` | 0.00574 | 0.0545 |
| 8 | `ma_cross_context__cusum_fill_pos_f` | 0.00371 | 0.0139 |
| 9 | `ma_geometry_ext__px_vs_xlong` | 0.00302 | 0.0100 |
| 10 | `ma_cross_context__cusum_bars_since_f` | 0.00285 | 0.0010 |
| 11 | `ma_geometry__close_pos_in_bar` | 0.00273 | 0.0000 |
| 12 | `ma_geometry__dist_z_50` | 0.00217 | 0.0162 |
| 13 | `ma_geometry__dist_min_20` | 0.00212 | 0.0537 |
| 14 | `ma_geometry__slope_short_streak` | 0.00143 | 0.0039 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__di_minus` | 3.54 ✅ |
| `ma_geometry__dist_min_20` | 3.30 ✅ |
| `ma_geometry__dist_z_50` | 3.23 ✅ |
| `ma_geometry__slope_short_streak` | 2.61 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 2.54 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.87 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.81 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.58 ✅ |
| `ma_cross_context__vol_x_adx` | 1.52 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.49 ✅ |
| `ma_geometry__bar_range` | 1.44 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.28 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.23 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.17 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02306, top_mi=0.0545, max_vif=3.54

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

![joint_ma_geometry_dist_pct_rank_200](plots/joint_ma_geometry_dist_pct_rank_200.png)

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
