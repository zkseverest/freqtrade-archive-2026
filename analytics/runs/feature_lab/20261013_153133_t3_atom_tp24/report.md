# Feature Lab: t3_atom_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 3.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 10, 'long': 40, 'kind': 'sma'}
**Pair:** `ATOM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__bb_width_20` | 0.02198 | 0.0241 |
| 2 | `ma_cross_context__adx_14` | 0.01289 | 0.0102 |
| 3 | `ma_geometry__lower_wick` | 0.01254 | 0.0000 |
| 4 | `ma_cross_context__adx_slope_5` | 0.01057 | 0.0541 |
| 5 | `ma_cross_context__cusum_rate_96` | 0.00987 | 0.0453 |
| 6 | `ma_cross_context__bb_width_rank_200` | 0.00944 | 0.0253 |
| 7 | `ma_cross_context__parkinson_20` | 0.00937 | 0.0000 |
| 8 | `ma_cross_context__dist_high_w1` | 0.00912 | 0.0198 |
| 9 | `ma_cross_context__range_m1_over_w1` | 0.00755 | 0.0146 |
| 10 | `ma_geometry__n_cross_100` | 0.00690 | 0.0443 |
| 11 | `ma_cross_context__adx_28` | 0.00676 | 0.0318 |
| 12 | `ma_cross_context__cusum_fill_neg_s` | 0.00427 | 0.0130 |
| 13 | `ma_geometry__dist_z_50` | 0.00377 | 0.0000 |
| 14 | `ma_geometry_ext__px_vs_xlong` | 0.00276 | 0.0105 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 6.27 ⚠️ |
| `ma_cross_context__parkinson_20` | 4.52 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 3.42 ✅ |
| `ma_cross_context__adx_28` | 3.16 ✅ |
| `ma_cross_context__dist_high_w1` | 2.85 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.85 ✅ |
| `ma_cross_context__adx_14` | 2.68 ✅ |
| `ma_geometry__dist_z_50` | 2.33 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.99 ✅ |
| `ma_cross_context__adx_slope_5` | 1.66 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.39 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.32 ✅ |
| `ma_geometry__n_cross_100` | 1.19 ✅ |
| `ma_geometry__lower_wick` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02198, top_mi=0.0541, max_vif=6.27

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

![joint_ma_cross_context_adx_14](plots/joint_ma_cross_context_adx_14.png)

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
