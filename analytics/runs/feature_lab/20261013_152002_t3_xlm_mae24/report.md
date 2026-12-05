# Feature Lab: t3_xlm_mae24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `XLM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__cusum_net_f` | 0.03230 | 0.0036 |
| 2 | `ma_cross_context__range_m1_over_w1` | 0.01573 | 0.0423 |
| 3 | `ma_geometry__lower_wick` | 0.01102 | 0.0000 |
| 4 | `ma_cross_context__adx_rank_200` | 0.00947 | 0.0154 |
| 5 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00851 | 0.0575 |
| 6 | `ma_geometry__n_cross_100` | 0.00755 | 0.0762 |
| 7 | `ma_geometry_ext__dist_curv_10` | 0.00566 | 0.0747 |
| 8 | `ma_cross_context__vol_rank_200` | 0.00496 | 0.0294 |
| 9 | `ma_geometry__dist` | 0.00471 | 0.0000 |
| 10 | `ma_geometry__dist_std_20` | 0.00448 | 0.0114 |
| 11 | `ma_geometry__approach_gap` | 0.00376 | 0.0116 |
| 12 | `ma_geometry__dist_lag5` | 0.00302 | 0.0000 |
| 13 | `ma_cross_context__parkinson_20` | 0.00253 | 0.0406 |
| 14 | `ma_cross_context__atr_ratio_7_28` | 0.00231 | 0.0649 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist` | 2.64 ✅ |
| `ma_geometry__dist_lag5` | 2.32 ✅ |
| `ma_geometry_ext__dist_curv_10` | 2.26 ✅ |
| `ma_cross_context__vol_rank_200` | 1.67 ✅ |
| `ma_geometry__dist_std_20` | 1.48 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.44 ✅ |
| `ma_cross_context__adx_rank_200` | 1.34 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.33 ✅ |
| `ma_cross_context__parkinson_20` | 1.22 ✅ |
| `ma_geometry__approach_gap` | 1.21 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.20 ✅ |
| `ma_cross_context__cusum_net_f` | 1.13 ✅ |
| `ma_geometry__n_cross_100` | 1.12 ✅ |
| `ma_geometry__lower_wick` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03230, top_mi=0.0762, max_vif=2.64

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

![joint_ma_cross_context_cusum_net_f](plots/joint_ma_cross_context_cusum_net_f.png)

![joint_ma_cross_context_range_m1_over_w1](plots/joint_ma_cross_context_range_m1_over_w1.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
