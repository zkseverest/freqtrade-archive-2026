# Feature Lab: t3_link_mae18

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'sma'}
**Pair:** `LINK/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry_ext__ma_long_env_pos` | 0.01214 | 0.0123 |
| 2 | `ma_geometry__upper_wick` | 0.01147 | 0.0197 |
| 3 | `ma_cross_context__parkinson_20` | 0.01146 | 0.0097 |
| 4 | `ma_cross_context__cusum_align_f_s` | 0.00982 | 0.0409 |
| 5 | `ma_cross_context__atr_change_10` | 0.00903 | 0.0440 |
| 6 | `ma_cross_context__dist_low_w1` | 0.00901 | 0.0019 |
| 7 | `ma_cross_context__dist_high_w2` | 0.00898 | 0.0163 |
| 8 | `ma_geometry__dist_min_20` | 0.00831 | 0.0000 |
| 9 | `ma_geometry__dist_pct_rank_200` | 0.00796 | 0.0373 |
| 10 | `ma_geometry__dist` | 0.00759 | 0.0197 |
| 11 | `ma_cross_context__bars_since_high_w1` | 0.00524 | 0.0369 |
| 12 | `ma_cross_context__adx_change_1` | 0.00486 | 0.0440 |
| 13 | `ma_geometry_ext__dist_curv_10` | 0.00469 | 0.0010 |
| 14 | `ma_cross_context__vol_x_adx` | 0.00419 | 0.0264 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist` | 3.56 ✅ |
| `ma_geometry_ext__ma_long_env_pos` | 3.23 ✅ |
| `ma_geometry_ext__dist_curv_10` | 3.12 ✅ |
| `ma_geometry__dist_min_20` | 2.76 ✅ |
| `ma_cross_context__dist_low_w1` | 2.33 ✅ |
| `ma_cross_context__dist_high_w2` | 1.65 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.64 ✅ |
| `ma_cross_context__vol_x_adx` | 1.39 ✅ |
| `ma_cross_context__atr_change_10` | 1.36 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.26 ✅ |
| `ma_cross_context__parkinson_20` | 1.23 ✅ |
| `ma_cross_context__adx_change_1` | 1.16 ✅ |
| `ma_geometry__upper_wick` | 1.09 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01214, top_mi=0.0440, max_vif=3.56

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_ext_ma_long_env_pos](plots/joint_ma_geometry_ext_ma_long_env_pos.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
