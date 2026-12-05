# Feature Lab: pp_dot_ch_rp24

**Target:** `ma_cross_path` {'horizon': 24, 'mode': 'regime_persist', 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **92**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__adx_change_1` | 0.04519 | 0.0507 |
| 2 | `ma_cross_context__vol_x_adx` | 0.01752 | 0.0296 |
| 3 | `ma_geometry__approach_gap` | 0.01733 | 0.0141 |
| 4 | `ma_cross_context__cusum_fill_neg_f` | 0.01089 | 0.0365 |
| 5 | `ma_geometry__upper_wick` | 0.01056 | 0.0224 |
| 6 | `ma_cross_context__adx_28` | 0.00867 | 0.0215 |
| 7 | `ma_geometry__dist` | 0.00775 | 0.0267 |
| 8 | `ma_geometry_ext__px_vs_mid` | 0.00770 | 0.0900 |
| 9 | `ma_geometry__prev_state_len` | 0.00738 | 0.0223 |
| 10 | `ma_geometry_ext__ma_long_env_pos` | 0.00736 | 0.0315 |
| 11 | `ma_cross_context__cusum_fill_pos_s` | 0.00556 | 0.0127 |
| 12 | `ma_geometry__body_to_range` | 0.00543 | 0.0634 |
| 13 | `ma_cross_context__vol_rank_200` | 0.00531 | 0.0021 |
| 14 | `ma_geometry_ext__atr_vs_dist` | 0.00526 | 0.0498 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 6.79 ⚠️ |
| `ma_geometry_ext__ma_long_env_pos` | 4.63 ✅ |
| `ma_geometry__dist` | 3.07 ✅ |
| `ma_cross_context__vol_x_adx` | 2.28 ✅ |
| `ma_cross_context__vol_rank_200` | 2.15 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.60 ✅ |
| `ma_cross_context__adx_change_1` | 1.53 ✅ |
| `ma_geometry__approach_gap` | 1.48 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.41 ✅ |
| `ma_cross_context__adx_28` | 1.39 ✅ |
| `ma_geometry__upper_wick` | 1.28 ✅ |
| `ma_geometry__prev_state_len` | 1.26 ✅ |
| `ma_geometry__body_to_range` | 1.26 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.21 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04519, top_mi=0.0900, max_vif=6.79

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

![joint_ma_cross_context_adx_change_1](plots/joint_ma_cross_context_adx_change_1.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_approach_gap](plots/joint_ma_geometry_approach_gap.png)
