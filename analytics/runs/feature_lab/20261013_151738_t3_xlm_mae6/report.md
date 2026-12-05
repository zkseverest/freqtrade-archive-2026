# Feature Lab: t3_xlm_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'sma'}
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
| 1 | `ma_geometry__dist_std_20` | 0.02184 | 0.0011 |
| 2 | `ma_cross_context__dist_low_w2` | 0.01680 | 0.0310 |
| 3 | `ma_cross_context__rvol_ratio_10_50` | 0.01304 | 0.0231 |
| 4 | `ma_geometry__dist_acc` | 0.01258 | 0.0000 |
| 5 | `ma_geometry__lower_wick` | 0.01222 | 0.0107 |
| 6 | `ma_geometry__slope_long_20` | 0.01145 | 0.0000 |
| 7 | `ma_cross_context__cusum_bars_since_s` | 0.01069 | 0.0406 |
| 8 | `ma_geometry_ext__curv_short_5` | 0.01001 | 0.0043 |
| 9 | `ma_geometry__dist_pct` | 0.00882 | 0.0625 |
| 10 | `ma_geometry__dist_lag5` | 0.00623 | 0.0054 |
| 11 | `ma_geometry__close_pos_in_bar` | 0.00586 | 0.0000 |
| 12 | `ma_geometry__slope_long_r2_20` | 0.00536 | 0.0182 |
| 13 | `ma_geometry__bar_above_long` | 0.00503 | 0.0273 |
| 14 | `ma_geometry__upper_wick` | 0.00427 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag5` | 5.02 ⚠️ |
| `ma_geometry__bar_above_long` | 3.26 ✅ |
| `ma_geometry_ext__curv_short_5` | 3.24 ✅ |
| `ma_geometry__slope_long_20` | 2.50 ✅ |
| `ma_geometry__dist_pct` | 2.14 ✅ |
| `ma_geometry__close_pos_in_bar` | 2.04 ✅ |
| `ma_geometry__dist_acc` | 2.03 ✅ |
| `ma_cross_context__dist_low_w2` | 1.58 ✅ |
| `ma_geometry__upper_wick` | 1.44 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.39 ✅ |
| `ma_geometry__dist_std_20` | 1.38 ✅ |
| `ma_geometry__lower_wick` | 1.28 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.20 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02184, top_mi=0.0625, max_vif=5.02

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

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)
