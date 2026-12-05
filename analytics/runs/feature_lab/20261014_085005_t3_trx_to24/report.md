# Feature Lab: t3_trx_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `TRX/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **97**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_rank_200` | 0.02747 | 0.0377 |
| 2 | `ma_geometry__dist_max_20` | 0.01596 | 0.0000 |
| 3 | `ma_cross_context__atr_change_10` | 0.01344 | 0.0061 |
| 4 | `ma_geometry_ext__ma_long_env_pos` | 0.00856 | 0.0223 |
| 5 | `ma_cross_context__adx_change_1` | 0.00759 | 0.0086 |
| 6 | `ma_cross_context__pos_in_m1` | 0.00649 | 0.0017 |
| 7 | `ma_geometry__dist_min_20` | 0.00585 | 0.0013 |
| 8 | `ma_cross_context__adx_slope_5` | 0.00525 | 0.0174 |
| 9 | `ma_geometry__lower_wick` | 0.00521 | 0.0024 |
| 10 | `ma_geometry_ext__px_vs_mid` | 0.00449 | 0.0083 |
| 11 | `ma_geometry__dist_pct` | 0.00440 | 0.0002 |
| 12 | `ma_cross_context__cusum_bars_since_s` | 0.00398 | 0.0049 |
| 13 | `ma_cross_context__pos_in_w2` | 0.00364 | 0.0046 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 5.87 ⚠️ |
| `ma_geometry_ext__ma_long_env_pos` | 5.16 ⚠️ |
| `ma_cross_context__pos_in_w2` | 3.19 ✅ |
| `ma_cross_context__adx_slope_5` | 2.58 ✅ |
| `ma_cross_context__adx_change_1` | 2.57 ✅ |
| `ma_cross_context__pos_in_m1` | 2.33 ✅ |
| `ma_geometry__dist_pct` | 1.96 ✅ |
| `ma_geometry__dist_min_20` | 1.94 ✅ |
| `ma_geometry__dist_max_20` | 1.77 ✅ |
| `ma_cross_context__atr_change_10` | 1.72 ✅ |
| `ma_cross_context__vol_rank_200` | 1.51 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.44 ✅ |
| `ma_geometry__lower_wick` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.02747, top_mi=0.0377, max_vif=5.87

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

![joint_ma_cross_context_atr_change_10](plots/joint_ma_cross_context_atr_change_10.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_dist_max_20](plots/joint_ma_geometry_dist_max_20.png)
