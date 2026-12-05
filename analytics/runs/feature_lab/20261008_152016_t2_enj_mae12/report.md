# Feature Lab: t2_enj_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `ENJ/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **12**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry_ext__px_vs_xlong` | 0.01871 | 0.0909 |
| 2 | `ma_cross_context__rvol_ratio_10_50` | 0.01615 | 0.0001 |
| 3 | `ma_geometry_ext__ma_long_env_pos` | 0.01267 | 0.0505 |
| 4 | `ma_geometry_ext__curv_short_5` | 0.00952 | 0.0044 |
| 5 | `ma_geometry__slope_long_r2_20` | 0.00703 | 0.0146 |
| 6 | `ma_geometry__dist_min_20` | 0.00680 | 0.0805 |
| 7 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00589 | 0.0138 |
| 8 | `ma_cross_context__cusum_fill_neg_f` | 0.00552 | 0.0367 |
| 9 | `ma_geometry__dist_max_20` | 0.00448 | 0.0399 |
| 10 | `ma_cross_context__pos_in_w1` | 0.00330 | 0.0109 |
| 11 | `ma_cross_context__bb_width_20` | 0.00155 | 0.0005 |
| 12 | `ma_geometry__dist_pct_rank_200` | 0.00129 | 0.0156 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__ma_long_env_pos` | 7.33 ⚠️ |
| `ma_cross_context__pos_in_w1` | 6.66 ⚠️ |
| `ma_geometry__dist_min_20` | 2.76 ✅ |
| `ma_geometry__dist_max_20` | 2.12 ✅ |
| `ma_geometry_ext__curv_short_5` | 2.04 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 2.03 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.44 ✅ |
| `ma_cross_context__bb_width_20` | 1.41 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.17 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.15 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.14 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=12, top_perm=0.01871, top_mi=0.0909, max_vif=7.33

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

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)

![joint_ma_geometry_ext_ma_long_env_pos](plots/joint_ma_geometry_ext_ma_long_env_pos.png)

![joint_ma_geometry_ext_px_vs_xlong](plots/joint_ma_geometry_ext_px_vs_xlong.png)
