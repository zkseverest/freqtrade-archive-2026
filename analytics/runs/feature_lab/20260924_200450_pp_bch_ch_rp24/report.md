# Feature Lab: pp_bch_ch_rp24

**Target:** `ma_cross_path` {'horizon': 24, 'mode': 'regime_persist', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry_ext__curv_long_10` | 0.00518 | 0.0312 |
| 2 | `ma_geometry__dist_std_20` | 0.00374 | 0.0000 |
| 3 | `ma_geometry__dist_lag3` | 0.00346 | 0.0232 |
| 4 | `ma_cross_context__cusum_fill_neg_f` | 0.00322 | 0.0227 |
| 5 | `ma_geometry__bar_range` | 0.00297 | 0.0047 |
| 6 | `ma_geometry_ext__dist_curv_10` | 0.00284 | 0.0433 |
| 7 | `ma_geometry__dist_z_50` | 0.00258 | 0.0000 |
| 8 | `ma_geometry__upper_wick` | 0.00233 | 0.0151 |
| 9 | `ma_cross_context__cusum_align_f_s` | 0.00201 | 0.0259 |
| 10 | `ma_geometry__dist_min_20` | 0.00186 | 0.0000 |
| 11 | `ma_geometry__dist_lag1` | 0.00169 | 0.0326 |
| 12 | `ma_geometry_ext__ribbon_order` | 0.00137 | 0.0048 |
| 13 | `ma_cross_context__parkinson_20` | 0.00128 | 0.0198 |
| 14 | `ma_cross_context__cusum_bars_since_f` | 0.00074 | 0.0134 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_min_20` | 6.92 ⚠️ |
| `ma_geometry__dist_lag3` | 6.11 ⚠️ |
| `ma_geometry_ext__curv_long_10` | 4.82 ✅ |
| `ma_geometry_ext__dist_curv_10` | 3.90 ✅ |
| `ma_geometry__dist_lag1` | 3.24 ✅ |
| `ma_geometry__dist_std_20` | 2.86 ✅ |
| `ma_geometry__dist_z_50` | 2.17 ✅ |
| `ma_geometry_ext__ribbon_order` | 1.97 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.81 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.79 ✅ |
| `ma_geometry__bar_range` | 1.42 ✅ |
| `ma_geometry__upper_wick` | 1.27 ✅ |
| `ma_cross_context__parkinson_20` | 1.10 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00518, top_mi=0.0433, max_vif=6.92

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

![joint_ma_geometry_dist_lag3](plots/joint_ma_geometry_dist_lag3.png)

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)

![joint_ma_geometry_ext_curv_long_10](plots/joint_ma_geometry_ext_curv_long_10.png)
