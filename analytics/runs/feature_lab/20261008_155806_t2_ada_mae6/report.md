# Feature Lab: t2_ada_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 12, 'long': 48, 'kind': 'ema'}
**Pair:** `ADA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.02601 | 0.0087 |
| 2 | `ma_geometry__dist_lag5` | 0.01207 | 0.0300 |
| 3 | `ma_cross_context__bb_width_20` | 0.01031 | 0.0549 |
| 4 | `ma_cross_context__adx_rank_200` | 0.00890 | 0.0651 |
| 5 | `ma_geometry__n_cross_100` | 0.00749 | 0.0072 |
| 6 | `ma_geometry__lower_wick` | 0.00694 | 0.0655 |
| 7 | `ma_cross_context__bb_width_rank_200` | 0.00627 | 0.0343 |
| 8 | `ma_cross_context__adx_fast_slow` | 0.00544 | 0.0058 |
| 9 | `ma_cross_context__cusum_net_f` | 0.00447 | 0.0002 |
| 10 | `ma_cross_context__squeeze_age` | 0.00170 | 0.0161 |
| 11 | `ma_cross_context__vol_rank_200` | 0.00136 | 0.0920 |
| 12 | `ma_geometry_ext__xlong_slope_20` | 0.00089 | 0.0469 |
| 13 | `ma_cross_context__break_w1_x_dir` | 0.00080 | 0.0285 |
| 14 | `ma_cross_context__cusum_align_f_s` | 0.00057 | 0.0239 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 7.31 ⚠️ |
| `ma_cross_context__parkinson_20` | 5.42 ⚠️ |
| `ma_cross_context__bb_width_rank_200` | 5.20 ⚠️ |
| `ma_cross_context__vol_rank_200` | 2.85 ✅ |
| `ma_geometry__dist_lag5` | 2.43 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 2.25 ✅ |
| `ma_cross_context__adx_rank_200` | 1.69 ✅ |
| `ma_cross_context__squeeze_age` | 1.53 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.48 ✅ |
| `ma_cross_context__cusum_net_f` | 1.28 ✅ |
| `ma_geometry__n_cross_100` | 1.20 ✅ |
| `ma_geometry__lower_wick` | 1.08 ✅ |
| `ma_cross_context__break_w1_x_dir` | 1.08 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02601, top_mi=0.0920, max_vif=7.31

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

![joint_ma_geometry_dist_lag5](plots/joint_ma_geometry_dist_lag5.png)
