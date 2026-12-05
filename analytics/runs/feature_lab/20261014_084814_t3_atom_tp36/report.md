# Feature Lab: t3_atom_tp36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.5, 'tp_mult': 3.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 10, 'long': 40, 'kind': 'sma'}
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
| 1 | `ma_cross_context__cusum_rate_96` | 0.01071 | 0.0451 |
| 2 | `ma_cross_context__parkinson_20` | 0.01034 | 0.0000 |
| 3 | `ma_cross_context__expansion_age` | 0.00669 | 0.0239 |
| 4 | `ma_cross_context__dist_high_w2` | 0.00646 | 0.0765 |
| 5 | `ma_geometry__body` | 0.00609 | 0.0212 |
| 6 | `ma_cross_context__adx_slope_5` | 0.00550 | 0.0424 |
| 7 | `ma_geometry_ext__bars_to_cross_est` | 0.00491 | 0.0174 |
| 8 | `ma_cross_context__pos_in_w2` | 0.00434 | 0.0154 |
| 9 | `ma_geometry__slope_long_r2_20` | 0.00434 | 0.0000 |
| 10 | `ma_geometry__prev_state_len` | 0.00408 | 0.0000 |
| 11 | `ma_cross_context__adx_28` | 0.00296 | 0.0160 |
| 12 | `ma_geometry__slope_short_streak` | 0.00257 | 0.0000 |
| 13 | `ma_cross_context__pos_in_w1` | 0.00230 | 0.0130 |
| 14 | `ma_cross_context__bb_width_rank_200` | 0.00192 | 0.0602 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w2` | 3.85 ✅ |
| `ma_cross_context__dist_high_w2` | 3.20 ✅ |
| `ma_cross_context__pos_in_w1` | 2.90 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.82 ✅ |
| `ma_cross_context__adx_28` | 1.79 ✅ |
| `ma_cross_context__adx_slope_5` | 1.71 ✅ |
| `ma_geometry__body` | 1.70 ✅ |
| `ma_geometry__slope_short_streak` | 1.37 ✅ |
| `ma_cross_context__parkinson_20` | 1.35 ✅ |
| `ma_cross_context__expansion_age` | 1.29 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.22 ✅ |
| `ma_geometry__prev_state_len` | 1.20 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.13 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01071, top_mi=0.0765, max_vif=3.85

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

![joint_ma_cross_context_cusum_rate_96](plots/joint_ma_cross_context_cusum_rate_96.png)

![joint_ma_cross_context_expansion_age](plots/joint_ma_cross_context_expansion_age.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)
