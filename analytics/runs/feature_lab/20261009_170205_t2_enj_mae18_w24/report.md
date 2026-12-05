# Feature Lab: t2_enj_mae18_w24

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `ENJ/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.04378 | 0.0255 |
| 2 | `ma_cross_context__vol_rank_200` | 0.03163 | 0.0518 |
| 3 | `ma_cross_context__dist_low_w1` | 0.01341 | 0.0228 |
| 4 | `ma_geometry_ext__slope_short_std_20` | 0.01282 | 0.0807 |
| 5 | `ma_geometry__dist_lag5` | 0.00972 | 0.0076 |
| 6 | `ma_geometry__lower_wick` | 0.00891 | 0.0140 |
| 7 | `ma_geometry__slope_long_20` | 0.00599 | 0.0000 |
| 8 | `ma_geometry_ext__px_vs_xlong` | 0.00586 | 0.0488 |
| 9 | `ma_cross_context__cusum_align_f_s` | 0.00562 | 0.0059 |
| 10 | `ma_cross_context__dist_high_w2` | 0.00456 | 0.0286 |
| 11 | `ma_geometry__dist_pct_rank_200` | 0.00374 | 0.0281 |
| 12 | `ma_geometry__body_to_range` | 0.00355 | 0.0328 |
| 13 | `ma_cross_context__cusum_net_f` | 0.00311 | 0.0038 |
| 14 | `ma_geometry__n_cross_100` | 0.00240 | 0.0268 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_20` | 5.48 ⚠️ |
| `ma_geometry_ext__px_vs_xlong` | 5.36 ⚠️ |
| `ma_geometry__dist_lag5` | 3.54 ✅ |
| `ma_cross_context__dist_high_w2` | 3.19 ✅ |
| `ma_cross_context__dist_low_w1` | 2.30 ✅ |
| `ma_cross_context__vol_rank_200` | 1.62 ✅ |
| `ma_cross_context__parkinson_20` | 1.50 ✅ |
| `ma_geometry__n_cross_100` | 1.23 ✅ |
| `ma_geometry__lower_wick` | 1.21 ✅ |
| `ma_geometry__body_to_range` | 1.19 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.17 ✅ |
| `ma_cross_context__cusum_net_f` | 1.13 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.11 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04378, top_mi=0.0807, max_vif=5.48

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

![joint_ma_cross_context_dist_low_w1](plots/joint_ma_cross_context_dist_low_w1.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
