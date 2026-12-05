# Feature Lab: t3_xlm_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 10, 'long': 50, 'kind': 'sma'}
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
| 1 | `ma_cross_context__dist_low_w2` | 0.02023 | 0.0444 |
| 2 | `ma_cross_context__vol_rank_200` | 0.01221 | 0.0485 |
| 3 | `ma_geometry__bar_range` | 0.01092 | 0.0101 |
| 4 | `ma_geometry_ext__dist_curv_10` | 0.00908 | 0.0058 |
| 5 | `ma_geometry__efficiency_20` | 0.00395 | 0.0257 |
| 6 | `ma_cross_context__atr_change_10` | 0.00363 | 0.0459 |
| 7 | `ma_geometry__body` | 0.00313 | 0.0416 |
| 8 | `ma_cross_context__vol_x_adx` | 0.00267 | 0.0104 |
| 9 | `ma_cross_context__cusum_last_sign_f` | 0.00095 | 0.0357 |
| 10 | `ma_geometry__lower_wick` | 0.00091 | 0.0124 |
| 11 | `ma_geometry__dist_lag5` | 0.00089 | 0.0252 |
| 12 | `ma_geometry__n_cross_50` | 0.00060 | 0.0000 |
| 13 | `ma_geometry_ext__slope_short_std_20` | 0.00054 | 0.0021 |
| 14 | `ma_cross_context__expansion_age` | 0.00049 | 0.0151 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_x_adx` | 2.62 ✅ |
| `ma_cross_context__vol_rank_200` | 2.46 ✅ |
| `ma_geometry_ext__dist_curv_10` | 2.19 ✅ |
| `ma_geometry__dist_lag5` | 2.18 ✅ |
| `ma_cross_context__cusum_last_sign_f` | 2.16 ✅ |
| `ma_cross_context__atr_change_10` | 1.66 ✅ |
| `ma_geometry__bar_range` | 1.59 ✅ |
| `ma_cross_context__expansion_age` | 1.40 ✅ |
| `ma_geometry__lower_wick` | 1.39 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.38 ✅ |
| `ma_geometry__body` | 1.32 ✅ |
| `ma_geometry__efficiency_20` | 1.30 ✅ |
| `ma_cross_context__dist_low_w2` | 1.23 ✅ |
| `ma_geometry__n_cross_50` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02023, top_mi=0.0485, max_vif=2.62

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

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)
