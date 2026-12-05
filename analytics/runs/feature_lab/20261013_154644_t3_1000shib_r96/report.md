# Feature Lab: t3_1000shib_r96

**Target:** `ma_cross_outcome` {'horizon': 96, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 8, 'long': 34, 'kind': 'sma'}
**Pair:** `1000SHIB/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__rvol_ratio_10_50` | 0.00982 | 0.0083 |
| 2 | `ma_geometry__px_vs_long_pct` | 0.00966 | 0.0988 |
| 3 | `ma_cross_context__pos_in_m1` | 0.00833 | 0.0250 |
| 4 | `ma_geometry__efficiency_20` | 0.00613 | 0.0102 |
| 5 | `ma_cross_context__dist_low_w2` | 0.00534 | 0.0138 |
| 6 | `ma_cross_context__adx_rank_200` | 0.00459 | 0.0333 |
| 7 | `ma_geometry__slope_short_streak` | 0.00404 | 0.0256 |
| 8 | `ma_geometry_ext__ma_long_env_pos` | 0.00372 | 0.0257 |
| 9 | `ma_geometry__n_cross_50` | 0.00295 | 0.0752 |
| 10 | `ma_geometry__body_to_range` | 0.00260 | 0.0083 |
| 11 | `ma_geometry_ext__ribbon_order` | 0.00251 | 0.0545 |
| 12 | `ma_geometry__slope_long_20` | 0.00241 | 0.0384 |
| 13 | `ma_cross_context__adx_change_1` | 0.00224 | 0.0183 |
| 14 | `ma_cross_context__adx_28` | 0.00201 | 0.0321 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__px_vs_long_pct` | 3.77 ✅ |
| `ma_geometry_ext__ma_long_env_pos` | 3.76 ✅ |
| `ma_geometry__slope_long_20` | 2.48 ✅ |
| `ma_geometry_ext__ribbon_order` | 2.10 ✅ |
| `ma_cross_context__adx_28` | 1.96 ✅ |
| `ma_cross_context__pos_in_m1` | 1.89 ✅ |
| `ma_cross_context__dist_low_w2` | 1.74 ✅ |
| `ma_cross_context__adx_rank_200` | 1.66 ✅ |
| `ma_geometry__slope_short_streak` | 1.52 ✅ |
| `ma_cross_context__adx_change_1` | 1.44 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.25 ✅ |
| `ma_geometry__efficiency_20` | 1.25 ✅ |
| `ma_geometry__n_cross_50` | 1.22 ✅ |
| `ma_geometry__body_to_range` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00982, top_mi=0.0988, max_vif=3.77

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

![joint_ma_cross_context_pos_in_m1](plots/joint_ma_cross_context_pos_in_m1.png)

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)

![joint_ma_geometry_px_vs_long_pct](plots/joint_ma_geometry_px_vs_long_pct.png)
