# Feature Lab: t4_op_r48

**Target:** `ma_cross_outcome` {'horizon': 48, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `OP/USDT:USDT` | **TF:** `2h` | **Range:** `20230101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__di_ratio` | 0.01042 | 0.1014 |
| 2 | `ma_cross_context__bb_width_20` | 0.00729 | 0.0468 |
| 3 | `ma_geometry__slope_short_r2_10` | 0.00664 | 0.0000 |
| 4 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00660 | 0.0165 |
| 5 | `ma_cross_context__vol_x_adx` | 0.00658 | 0.0315 |
| 6 | `ma_cross_context__cusum_rate_96` | 0.00435 | 0.1259 |
| 7 | `ma_geometry__dist_max_20` | 0.00382 | 0.0000 |
| 8 | `ma_geometry__dist_pct_rank_200` | 0.00336 | 0.0092 |
| 9 | `ma_cross_context__adx_rank_200` | 0.00334 | 0.0229 |
| 10 | `ma_cross_context__di_minus` | 0.00329 | 0.0000 |
| 11 | `ma_cross_context__adx_slope_5` | 0.00263 | 0.0325 |
| 12 | `ma_cross_context__pos_in_w2` | 0.00258 | 0.0459 |
| 13 | `ma_geometry__dist_z_50` | 0.00175 | 0.0724 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__di_ratio` | 6.78 ⚠️ |
| `ma_cross_context__di_minus` | 5.64 ⚠️ |
| `ma_cross_context__vol_x_adx` | 3.36 ✅ |
| `ma_cross_context__adx_rank_200` | 2.99 ✅ |
| `ma_geometry__dist_z_50` | 2.77 ✅ |
| `ma_geometry__dist_max_20` | 2.11 ✅ |
| `ma_cross_context__pos_in_w2` | 1.89 ✅ |
| `ma_cross_context__bb_width_20` | 1.78 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.51 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.39 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.38 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.34 ✅ |
| `ma_cross_context__adx_slope_5` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01042, top_mi=0.1259, max_vif=6.78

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_di_ratio](plots/joint_ma_cross_context_di_ratio.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
