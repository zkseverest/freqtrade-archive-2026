# Feature Lab: t4_sui_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 3.0, 'tp_mult': 8.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `SUI/USDT:USDT` | **TF:** `2h` | **Range:** `20240101-20260101`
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
| 1 | `ma_cross_context__adx_rank_200` | 0.04563 | 0.0431 |
| 2 | `ma_cross_context__adx_14` | 0.02423 | 0.0104 |
| 3 | `ma_cross_context__dist_high_w2` | 0.01784 | 0.0522 |
| 4 | `ma_geometry_ext__px_vs_xlong` | 0.01432 | 0.0502 |
| 5 | `ma_cross_context__adx_change_1` | 0.01427 | 0.0404 |
| 6 | `ma_geometry__n_cross_100` | 0.01374 | 0.0847 |
| 7 | `ma_geometry__approach_gap` | 0.01179 | 0.0097 |
| 8 | `ma_geometry_ext__dist_curv_10` | 0.01006 | 0.0096 |
| 9 | `ma_geometry__dist_std_20` | 0.00667 | 0.0431 |
| 10 | `ma_cross_context__adx_fast_slow` | 0.00611 | 0.0128 |
| 11 | `ma_geometry_ext__short_vs_mid` | 0.00529 | 0.0537 |
| 12 | `ma_cross_context__dist_high_w1` | 0.00234 | 0.0574 |
| 13 | `ma_cross_context__cusum_last_sign_s` | 0.00197 | 0.0218 |
| 14 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00169 | 0.0558 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__dist_curv_10` | 3.97 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 3.81 ✅ |
| `ma_cross_context__adx_14` | 3.79 ✅ |
| `ma_cross_context__adx_rank_200` | 3.48 ✅ |
| `ma_cross_context__dist_high_w1` | 3.05 ✅ |
| `ma_geometry_ext__short_vs_mid` | 2.35 ✅ |
| `ma_geometry__dist_std_20` | 2.10 ✅ |
| `ma_cross_context__dist_high_w2` | 1.92 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.53 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.31 ✅ |
| `ma_cross_context__adx_change_1` | 1.30 ✅ |
| `ma_geometry__approach_gap` | 1.26 ✅ |
| `ma_geometry__n_cross_100` | 1.25 ✅ |
| `ma_cross_context__cusum_last_sign_s` | 1.23 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04563, top_mi=0.0847, max_vif=3.97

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

![joint_ma_cross_context_adx_rank_200](plots/joint_ma_cross_context_adx_rank_200.png)

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)
