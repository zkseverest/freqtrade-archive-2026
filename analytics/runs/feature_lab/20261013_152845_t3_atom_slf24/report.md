# Feature Lab: t3_atom_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 3.0, 'short': 10, 'long': 40, 'kind': 'sma'}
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
| 1 | `ma_cross_context__adx_slope_5` | 0.00757 | 0.0255 |
| 2 | `ma_cross_context__bb_width_rank_200` | 0.00624 | 0.0332 |
| 3 | `ma_cross_context__pos_in_w2` | 0.00493 | 0.0041 |
| 4 | `ma_geometry_ext__atr_vs_dist` | 0.00398 | 0.0078 |
| 5 | `ma_geometry__dist_pct_rank_200` | 0.00376 | 0.0201 |
| 6 | `ma_cross_context__expansion_age` | 0.00308 | 0.0704 |
| 7 | `ma_cross_context__cusum_bars_since_f` | 0.00289 | 0.0082 |
| 8 | `ma_cross_context__vol_rank_200` | 0.00242 | 0.0364 |
| 9 | `ma_geometry__close_pos_in_bar` | 0.00231 | 0.0117 |
| 10 | `ma_geometry_ext__curv_short_5` | 0.00211 | 0.0179 |
| 11 | `ma_geometry__slope_short_streak` | 0.00206 | 0.0000 |
| 12 | `ma_geometry__dist` | 0.00081 | 0.0038 |
| 13 | `ma_cross_context__dist_high_w2` | 0.00070 | 0.0328 |
| 14 | `ma_geometry__n_cross_100` | 0.00060 | 0.0561 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist` | 2.91 ✅ |
| `ma_cross_context__pos_in_w2` | 2.82 ✅ |
| `ma_cross_context__dist_high_w2` | 2.79 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.63 ✅ |
| `ma_cross_context__vol_rank_200` | 2.52 ✅ |
| `ma_geometry_ext__curv_short_5` | 2.23 ✅ |
| `ma_geometry__slope_short_streak` | 2.00 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.68 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.67 ✅ |
| `ma_cross_context__adx_slope_5` | 1.34 ✅ |
| `ma_cross_context__expansion_age` | 1.29 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.14 ✅ |
| `ma_geometry__n_cross_100` | 1.10 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00757, top_mi=0.0704, max_vif=2.91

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

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_cross_context_pos_in_w2](plots/joint_ma_cross_context_pos_in_w2.png)
