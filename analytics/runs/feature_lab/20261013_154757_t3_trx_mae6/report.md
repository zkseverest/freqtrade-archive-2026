# Feature Lab: t3_trx_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `TRX/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **97**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_high_m1` | 0.01247 | 0.0045 |
| 2 | `ma_cross_context__vol_rank_200` | 0.01184 | 0.0130 |
| 3 | `ma_cross_context__adx_slope_5` | 0.00839 | 0.0179 |
| 4 | `ma_geometry__n_cross_100` | 0.00465 | 0.0062 |
| 5 | `ma_geometry__body` | 0.00377 | 0.0199 |
| 6 | `ma_cross_context__range_w1` | 0.00268 | 0.0143 |
| 7 | `ma_geometry_ext__bars_to_cross_est` | 0.00261 | 0.0327 |
| 8 | `ma_geometry__dist_pct` | 0.00249 | 0.0128 |
| 9 | `ma_geometry__dist_std_20` | 0.00236 | 0.0139 |
| 10 | `ma_cross_context__cusum_net_s` | 0.00214 | 0.0140 |
| 11 | `ma_geometry_ext__ma_long_env_pos` | 0.00206 | 0.0150 |
| 12 | `ma_geometry__lower_wick` | 0.00147 | 0.0000 |
| 13 | `ma_geometry__slope_short_streak` | 0.00145 | 0.0000 |
| 14 | `ma_geometry__upper_wick` | 0.00132 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__ma_long_env_pos` | 3.47 ✅ |
| `ma_geometry__body` | 2.27 ✅ |
| `ma_geometry__dist_pct` | 1.81 ✅ |
| `ma_cross_context__cusum_net_s` | 1.63 ✅ |
| `ma_cross_context__range_w1` | 1.56 ✅ |
| `ma_geometry__dist_std_20` | 1.42 ✅ |
| `ma_geometry__slope_short_streak` | 1.34 ✅ |
| `ma_cross_context__vol_rank_200` | 1.26 ✅ |
| `ma_cross_context__dist_high_m1` | 1.24 ✅ |
| `ma_cross_context__adx_slope_5` | 1.19 ✅ |
| `ma_geometry__upper_wick` | 1.10 ✅ |
| `ma_geometry__lower_wick` | 1.10 ✅ |
| `ma_geometry__n_cross_100` | 1.05 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01247, top_mi=0.0327, max_vif=3.47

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

![joint_ma_cross_context_dist_high_m1](plots/joint_ma_cross_context_dist_high_m1.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
