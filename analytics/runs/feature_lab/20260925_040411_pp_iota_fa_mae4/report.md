# Feature Lab: pp_iota_fa_mae4

**Target:** `ma_cross_quality` {'horizon': 4, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_low_w2` | 0.02101 | 0.0452 |
| 2 | `ma_geometry__dist_min_20` | 0.00982 | 0.0311 |
| 3 | `ma_cross_context__vol_x_adx` | 0.00917 | 0.0232 |
| 4 | `ma_geometry__efficiency_20` | 0.00898 | 0.0251 |
| 5 | `ma_geometry_ext__dist_curv_10` | 0.00645 | 0.0140 |
| 6 | `ma_geometry__slope_long_20` | 0.00527 | 0.0031 |
| 7 | `ma_cross_context__dist_high_w1` | 0.00519 | 0.0023 |
| 8 | `ma_geometry__dist` | 0.00415 | 0.0038 |
| 9 | `ma_cross_context__cusum_align_f_s` | 0.00339 | 0.0325 |
| 10 | `ma_geometry__bar_range` | 0.00295 | 0.0102 |
| 11 | `ma_geometry__body` | 0.00274 | 0.0000 |
| 12 | `ma_cross_context__pos_in_m1` | 0.00223 | 0.0016 |
| 13 | `ma_cross_context__pos_in_w2` | 0.00176 | 0.0444 |
| 14 | `ma_cross_context__pos_in_w1` | 0.00168 | 0.0119 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_20` | 7.61 ⚠️ |
| `ma_cross_context__pos_in_w2` | 5.70 ⚠️ |
| `ma_geometry__dist_min_20` | 5.55 ⚠️ |
| `ma_cross_context__pos_in_w1` | 5.17 ⚠️ |
| `ma_cross_context__dist_high_w1` | 4.20 ✅ |
| `ma_geometry__dist` | 3.06 ✅ |
| `ma_cross_context__dist_low_w2` | 2.76 ✅ |
| `ma_geometry_ext__dist_curv_10` | 2.50 ✅ |
| `ma_cross_context__pos_in_m1` | 2.39 ✅ |
| `ma_geometry__body` | 1.89 ✅ |
| `ma_geometry__bar_range` | 1.16 ✅ |
| `ma_geometry__efficiency_20` | 1.12 ✅ |
| `ma_cross_context__vol_x_adx` | 1.09 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02101, top_mi=0.0452, max_vif=7.61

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

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_dist_min_20](plots/joint_ma_geometry_dist_min_20.png)
