# Feature Lab: t2_doge_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 8.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `DOGE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_20` | 0.13665 | 0.0026 |
| 2 | `ma_cross_context__parkinson_20` | 0.02638 | 0.0091 |
| 3 | `ma_geometry__body` | 0.02005 | 0.0227 |
| 4 | `ma_geometry__bar_range` | 0.01509 | 0.0161 |
| 5 | `ma_cross_context__bb_width_rank_200` | 0.01195 | 0.0042 |
| 6 | `ma_geometry_ext__ribbon_width` | 0.01006 | 0.0100 |
| 7 | `ma_cross_context__cusum_net_s` | 0.00813 | 0.0170 |
| 8 | `ma_geometry__n_cross_100` | 0.00764 | 0.0216 |
| 9 | `ma_cross_context__squeeze_age` | 0.00648 | 0.0237 |
| 10 | `ma_cross_context__adx_28` | 0.00636 | 0.0007 |
| 11 | `ma_cross_context__cusum_fill_pos_f` | 0.00511 | 0.0431 |
| 12 | `ma_geometry_ext__atr_vs_dist` | 0.00442 | 0.0010 |
| 13 | `ma_cross_context__adx_fast_slow` | 0.00348 | 0.0022 |
| 14 | `ma_geometry_ext__mid_vs_long` | 0.00345 | 0.0049 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 7.87 ⚠️ |
| `ma_cross_context__parkinson_20` | 6.28 ⚠️ |
| `ma_cross_context__adx_28` | 3.27 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.88 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.99 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.91 ✅ |
| `ma_cross_context__cusum_net_s` | 1.55 ✅ |
| `ma_cross_context__squeeze_age` | 1.52 ✅ |
| `ma_geometry__body` | 1.34 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.31 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.29 ✅ |
| `ma_geometry__bar_range` | 1.27 ✅ |
| `ma_geometry__n_cross_100` | 1.24 ✅ |
| `ma_geometry_ext__mid_vs_long` | 1.22 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.13665, top_mi=0.0431, max_vif=7.87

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)
