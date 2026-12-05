# Feature Lab: t2_enj_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `ENJ/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry_ext__short_vs_mid` | 0.01866 | 0.0049 |
| 2 | `ma_geometry__body_to_range` | 0.01502 | 0.0092 |
| 3 | `ma_cross_context__cusum_fill_neg_s` | 0.01467 | 0.0034 |
| 4 | `ma_geometry_ext__dist_curv_10` | 0.00844 | 0.0051 |
| 5 | `ma_geometry__bar_range` | 0.00734 | 0.0201 |
| 6 | `ma_geometry__slope_long_r2_20` | 0.00640 | 0.0952 |
| 7 | `ma_geometry__dist_z_50` | 0.00607 | 0.0519 |
| 8 | `ma_geometry__dist_acc` | 0.00551 | 0.0375 |
| 9 | `ma_cross_context__dist_high_w2` | 0.00449 | 0.0190 |
| 10 | `ma_geometry__slope_short_r2_10` | 0.00368 | 0.0000 |
| 11 | `ma_cross_context__adx_rank_200` | 0.00218 | 0.0251 |
| 12 | `ma_geometry__slope_long_20` | 0.00143 | 0.0000 |
| 13 | `ma_geometry_ext__bars_to_cross_est` | 0.00140 | 0.0623 |
| 14 | `ma_geometry__dist_min_20` | 0.00132 | 0.0064 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_20` | 7.58 ⚠️ |
| `ma_geometry__dist_min_20` | 6.80 ⚠️ |
| `ma_geometry__dist_z_50` | 4.34 ✅ |
| `ma_geometry_ext__short_vs_mid` | 3.74 ✅ |
| `ma_cross_context__dist_high_w2` | 1.75 ✅ |
| `ma_geometry_ext__dist_curv_10` | 1.67 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.34 ✅ |
| `ma_geometry__dist_acc` | 1.21 ✅ |
| `ma_cross_context__adx_rank_200` | 1.14 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.12 ✅ |
| `ma_geometry__bar_range` | 1.10 ✅ |
| `ma_geometry__body_to_range` | 1.09 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.06 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01866, top_mi=0.0952, max_vif=7.58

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

![joint_ma_cross_context_cusum_fill_neg_s](plots/joint_ma_cross_context_cusum_fill_neg_s.png)

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)

![joint_ma_geometry_ext_short_vs_mid](plots/joint_ma_geometry_ext_short_vs_mid.png)
