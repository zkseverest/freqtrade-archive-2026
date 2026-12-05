# Feature Lab: t3_1000shib_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 8, 'long': 34, 'kind': 'sma'}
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
| 1 | `ma_cross_context__bb_width_20` | 0.02467 | 0.0252 |
| 2 | `ma_cross_context__vol_rank_200` | 0.01934 | 0.0179 |
| 3 | `ma_geometry_ext__curv_short_5` | 0.01253 | 0.0258 |
| 4 | `ma_geometry_ext__slope_short_std_20` | 0.00691 | 0.0084 |
| 5 | `ma_geometry__bar_range` | 0.00668 | 0.0000 |
| 6 | `ma_cross_context__adx_28` | 0.00588 | 0.0006 |
| 7 | `ma_cross_context__parkinson_20` | 0.00500 | 0.0157 |
| 8 | `ma_cross_context__vol_x_adx` | 0.00327 | 0.0212 |
| 9 | `ma_geometry__dist_std_20` | 0.00165 | 0.0292 |
| 10 | `ma_geometry__px_vs_long_pct` | 0.00163 | 0.0289 |
| 11 | `ma_cross_context__dist_low_w2` | 0.00154 | 0.0069 |
| 12 | `ma_cross_context__atr_ratio_7_28` | 0.00146 | 0.0066 |
| 13 | `ma_cross_context__bars_since_high_w1` | 0.00142 | 0.0149 |
| 14 | `ma_geometry__dist_lag1` | 0.00140 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 9.99 ⚠️ |
| `ma_cross_context__parkinson_20` | 8.28 ⚠️ |
| `ma_cross_context__vol_rank_200` | 2.94 ✅ |
| `ma_cross_context__vol_x_adx` | 2.91 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 2.50 ✅ |
| `ma_geometry_ext__curv_short_5` | 2.45 ✅ |
| `ma_geometry__dist_lag1` | 2.38 ✅ |
| `ma_geometry__px_vs_long_pct` | 2.06 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.91 ✅ |
| `ma_geometry__dist_std_20` | 1.87 ✅ |
| `ma_cross_context__adx_28` | 1.62 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.48 ✅ |
| `ma_cross_context__dist_low_w2` | 1.21 ✅ |
| `ma_geometry__bar_range` | 1.17 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02467, top_mi=0.0292, max_vif=9.99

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_ext_curv_short_5](plots/joint_ma_geometry_ext_curv_short_5.png)
