# Feature Lab: t2_dash_slf48

**Target:** `ma_cross_stop_survival` {'horizon': 48, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `DASH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__efficiency_20` | 0.01393 | 0.0199 |
| 2 | `ma_cross_context__cusum_fill_neg_f` | 0.01185 | 0.0238 |
| 3 | `ma_geometry__upper_wick` | 0.00564 | 0.0000 |
| 4 | `ma_cross_context__bb_width_rank_200` | 0.00338 | 0.0095 |
| 5 | `ma_geometry_ext__mid_vs_long` | 0.00278 | 0.0088 |
| 6 | `ma_cross_context__dist_low_w1` | 0.00240 | 0.0321 |
| 7 | `ma_cross_context__adx_14` | 0.00193 | 0.0021 |
| 8 | `ma_geometry__lower_wick` | 0.00160 | 0.0205 |
| 9 | `ma_cross_context__squeeze_age` | 0.00144 | 0.0145 |
| 10 | `ma_geometry__dist_lag5` | 0.00144 | 0.0000 |
| 11 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00064 | 0.0319 |
| 12 | `ma_geometry__slope_short_r2_10` | 0.00063 | 0.0012 |
| 13 | `ma_cross_context__expansion_age` | 0.00063 | 0.0109 |
| 14 | `ma_geometry__dist_pct_rank_200` | 0.00042 | 0.0027 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag5` | 3.62 ✅ |
| `ma_geometry_ext__mid_vs_long` | 3.24 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.36 ✅ |
| `ma_cross_context__squeeze_age` | 1.57 ✅ |
| `ma_cross_context__adx_14` | 1.43 ✅ |
| `ma_cross_context__dist_low_w1` | 1.37 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.30 ✅ |
| `ma_cross_context__expansion_age` | 1.29 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.20 ✅ |
| `ma_geometry__efficiency_20` | 1.18 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.15 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.13 ✅ |
| `ma_geometry__lower_wick` | 1.06 ✅ |
| `ma_geometry__upper_wick` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01393, top_mi=0.0321, max_vif=3.62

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

![joint_ma_cross_context_cusum_fill_neg_f](plots/joint_ma_cross_context_cusum_fill_neg_f.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
