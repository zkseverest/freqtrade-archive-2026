# Feature Lab: t3_atom_mae36_w24

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'sma'}
**Pair:** `ATOM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__adx_slope_5` | 0.03125 | 0.0069 |
| 2 | `ma_geometry__lower_wick` | 0.02259 | 0.0665 |
| 3 | `ma_cross_context__bb_width_20` | 0.02237 | 0.0027 |
| 4 | `ma_geometry__dist_pct_rank_200` | 0.01758 | 0.0295 |
| 5 | `ma_cross_context__vol_rank_200` | 0.01548 | 0.0270 |
| 6 | `ma_geometry__dist_std_20` | 0.00722 | 0.0000 |
| 7 | `ma_cross_context__pos_in_w2` | 0.00564 | 0.0119 |
| 8 | `ma_geometry__dist` | 0.00409 | 0.0317 |
| 9 | `ma_cross_context__cusum_dir_agree` | 0.00246 | 0.0160 |
| 10 | `ma_cross_context__cusum_fill_pos_f` | 0.00246 | 0.0226 |
| 11 | `ma_cross_context__rvol_ratio_10_50` | 0.00233 | 0.0136 |
| 12 | `ma_cross_context__vol_x_adx` | 0.00216 | 0.0524 |
| 13 | `ma_geometry__dist_acc` | 0.00162 | 0.0018 |
| 14 | `ma_geometry_ext__ribbon_width` | 0.00149 | 0.0262 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_rank_200` | 2.46 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.35 ✅ |
| `ma_cross_context__vol_x_adx` | 2.25 ✅ |
| `ma_geometry__dist_std_20` | 2.18 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.67 ✅ |
| `ma_cross_context__bb_width_20` | 1.50 ✅ |
| `ma_cross_context__adx_slope_5` | 1.44 ✅ |
| `ma_geometry__dist` | 1.35 ✅ |
| `ma_cross_context__pos_in_w2` | 1.30 ✅ |
| `ma_geometry__dist_acc` | 1.29 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.22 ✅ |
| `ma_geometry__lower_wick` | 1.21 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.13 ✅ |
| `ma_cross_context__cusum_dir_agree` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03125, top_mi=0.0665, max_vif=2.46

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
