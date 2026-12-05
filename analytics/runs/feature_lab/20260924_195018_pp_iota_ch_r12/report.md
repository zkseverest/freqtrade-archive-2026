# Feature Lab: pp_iota_ch_r12

**Target:** `ma_cross_outcome` {'horizon': 12, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 20, 'long': 100, 'kind': 'wma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__adx_14` | 0.01835 | 0.0922 |
| 2 | `ma_cross_context__range_w1` | 0.01351 | 0.0486 |
| 3 | `ma_geometry_ext__bars_since_px_cross_short` | 0.01238 | 0.0427 |
| 4 | `ma_cross_context__bars_since_high_w1` | 0.01127 | 0.0298 |
| 5 | `ma_geometry__slope_long_3` | 0.01099 | 0.0832 |
| 6 | `ma_geometry__bar_range` | 0.00954 | 0.0329 |
| 7 | `ma_cross_context__di_minus` | 0.00745 | 0.0796 |
| 8 | `ma_cross_context__parkinson_20` | 0.00659 | 0.0085 |
| 9 | `ma_cross_context__adx_change_1` | 0.00406 | 0.0066 |
| 10 | `ma_geometry__dist_z_50` | 0.00364 | 0.0123 |
| 11 | `ma_cross_context__dist_high_w2` | 0.00304 | 0.0308 |
| 12 | `ma_geometry__slope_long_10` | 0.00178 | 0.0164 |
| 13 | `ma_geometry__slope_short_streak` | 0.00055 | 0.0006 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_3` | 6.95 ⚠️ |
| `ma_geometry__slope_long_10` | 5.09 ⚠️ |
| `ma_cross_context__di_minus` | 4.26 ✅ |
| `ma_geometry__dist_z_50` | 3.96 ✅ |
| `ma_geometry__slope_short_streak` | 2.49 ✅ |
| `ma_cross_context__dist_high_w2` | 2.30 ✅ |
| `ma_cross_context__range_w1` | 1.70 ✅ |
| `ma_cross_context__adx_14` | 1.44 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.40 ✅ |
| `ma_cross_context__adx_change_1` | 1.40 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.34 ✅ |
| `ma_geometry__bar_range` | 1.34 ✅ |
| `ma_cross_context__parkinson_20` | 1.15 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01835, top_mi=0.0922, max_vif=6.95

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

![joint_ma_cross_context_adx_14](plots/joint_ma_cross_context_adx_14.png)

![joint_ma_cross_context_range_w1](plots/joint_ma_cross_context_range_w1.png)

![joint_ma_geometry_ext_bars_since_px_cross_short](plots/joint_ma_geometry_ext_bars_since_px_cross_short.png)
