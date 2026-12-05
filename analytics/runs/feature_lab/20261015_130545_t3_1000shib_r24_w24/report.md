# Feature Lab: t3_1000shib_r24_w24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 8, 'long': 34, 'kind': 'sma'}
**Pair:** `1000SHIB/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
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
| 1 | `ma_geometry__px_vs_long_pct` | 0.01944 | 0.0237 |
| 2 | `ma_geometry__lower_wick` | 0.01539 | 0.0459 |
| 3 | `ma_cross_context__dist_high_w1` | 0.01387 | 0.0114 |
| 4 | `ma_cross_context__di_ratio` | 0.00601 | 0.0177 |
| 5 | `ma_cross_context__rvol_ratio_10_50` | 0.00520 | 0.0205 |
| 6 | `ma_cross_context__dist_low_w2` | 0.00388 | 0.0055 |
| 7 | `ma_cross_context__adx_28` | 0.00301 | 0.0088 |
| 8 | `ma_cross_context__pos_in_m1` | 0.00290 | 0.0135 |
| 9 | `ma_cross_context__bars_since_high_w1` | 0.00287 | 0.0524 |
| 10 | `ma_cross_context__vol_x_adx` | 0.00235 | 0.0969 |
| 11 | `ma_cross_context__adx_change_1` | 0.00225 | 0.0510 |
| 12 | `ma_cross_context__cusum_net_f` | 0.00177 | 0.0461 |
| 13 | `ma_geometry_ext__ribbon_order` | 0.00174 | 0.0270 |
| 14 | `ma_geometry_ext__dist_reg_r2_10` | 0.00160 | 0.0071 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__px_vs_long_pct` | 2.66 ✅ |
| `ma_cross_context__di_ratio` | 2.35 ✅ |
| `ma_cross_context__dist_high_w1` | 2.03 ✅ |
| `ma_cross_context__adx_28` | 1.95 ✅ |
| `ma_cross_context__vol_x_adx` | 1.83 ✅ |
| `ma_cross_context__pos_in_m1` | 1.75 ✅ |
| `ma_geometry_ext__ribbon_order` | 1.68 ✅ |
| `ma_cross_context__dist_low_w2` | 1.67 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.65 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.56 ✅ |
| `ma_cross_context__adx_change_1` | 1.38 ✅ |
| `ma_geometry__lower_wick` | 1.28 ✅ |
| `ma_cross_context__cusum_net_f` | 1.18 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01944, top_mi=0.0969, max_vif=2.66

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

![joint_ma_cross_context_dist_high_w1](plots/joint_ma_cross_context_dist_high_w1.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)

![joint_ma_geometry_px_vs_long_pct](plots/joint_ma_geometry_px_vs_long_pct.png)
