# Feature Lab: t3_1000shib_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'sma'}
**Pair:** `1000SHIB/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__dist` | 0.02381 | 0.0186 |
| 2 | `ma_geometry__upper_wick` | 0.01964 | 0.0153 |
| 3 | `ma_geometry__lower_wick` | 0.01540 | 0.0190 |
| 4 | `ma_cross_context__di_ratio` | 0.01050 | 0.0107 |
| 5 | `ma_cross_context__squeeze_age` | 0.01038 | 0.0035 |
| 6 | `ma_cross_context__bb_width_20` | 0.00976 | 0.0322 |
| 7 | `ma_geometry_ext__atr_vs_dist` | 0.00908 | 0.0463 |
| 8 | `ma_geometry_ext__xlong_slope_20` | 0.00614 | 0.0072 |
| 9 | `ma_geometry__dist_min_20` | 0.00605 | 0.0230 |
| 10 | `ma_cross_context__pos_in_w2` | 0.00605 | 0.0408 |
| 11 | `ma_geometry_ext__ribbon_order` | 0.00450 | 0.0484 |
| 12 | `ma_geometry__dist_std_20` | 0.00411 | 0.0125 |
| 13 | `ma_cross_context__bb_width_rank_200` | 0.00395 | 0.0302 |
| 14 | `ma_cross_context__adx_slope_5` | 0.00390 | 0.0500 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_min_20` | 3.53 ✅ |
| `ma_cross_context__pos_in_w2` | 2.54 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.53 ✅ |
| `ma_geometry__dist` | 2.48 ✅ |
| `ma_geometry__dist_std_20` | 2.37 ✅ |
| `ma_cross_context__di_ratio` | 2.35 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 2.18 ✅ |
| `ma_geometry_ext__ribbon_order` | 2.18 ✅ |
| `ma_cross_context__bb_width_20` | 1.99 ✅ |
| `ma_cross_context__squeeze_age` | 1.57 ✅ |
| `ma_cross_context__adx_slope_5` | 1.26 ✅ |
| `ma_geometry__lower_wick` | 1.16 ✅ |
| `ma_geometry__upper_wick` | 1.12 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02381, top_mi=0.0500, max_vif=3.53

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

![joint_ma_geometry_dist](plots/joint_ma_geometry_dist.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
