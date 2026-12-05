# Feature Lab: t3_eth_slf48

**Target:** `ma_cross_stop_survival` {'horizon': 48, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 12, 'long': 48, 'kind': 'wma'}
**Pair:** `ETH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry_ext__curv_short_5` | 0.01172 | 0.0156 |
| 2 | `ma_geometry__dist_std_20` | 0.01127 | 0.0177 |
| 3 | `ma_geometry__dist_lag5` | 0.01047 | 0.0000 |
| 4 | `ma_cross_context__bars_since_high_w1` | 0.01040 | 0.0289 |
| 5 | `ma_cross_context__bb_width_20` | 0.00896 | 0.0015 |
| 6 | `ma_geometry_ext__ribbon_width` | 0.00770 | 0.0000 |
| 7 | `ma_cross_context__cusum_fill_neg_s` | 0.00612 | 0.0775 |
| 8 | `ma_cross_context__cusum_bars_since_f` | 0.00470 | 0.0154 |
| 9 | `ma_cross_context__di_plus` | 0.00321 | 0.0030 |
| 10 | `ma_cross_context__gap_low_w1_m1` | 0.00319 | 0.0368 |
| 11 | `ma_cross_context__cusum_fill_neg_f` | 0.00309 | 0.0308 |
| 12 | `ma_cross_context__di_minus` | 0.00257 | 0.0208 |
| 13 | `ma_cross_context__range_m1_over_w1` | 0.00249 | 0.0100 |
| 14 | `ma_geometry_ext__px_vs_mid` | 0.00242 | 0.0003 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 7.92 ⚠️ |
| `ma_geometry__dist_lag5` | 4.84 ✅ |
| `ma_geometry_ext__curv_short_5` | 3.88 ✅ |
| `ma_cross_context__di_plus` | 3.28 ✅ |
| `ma_cross_context__di_minus` | 2.99 ✅ |
| `ma_geometry__dist_std_20` | 1.99 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.74 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.69 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.67 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.52 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.50 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.46 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.40 ✅ |
| `ma_cross_context__bb_width_20` | 1.34 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01172, top_mi=0.0775, max_vif=7.92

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

![joint_ma_geometry_dist_lag5](plots/joint_ma_geometry_dist_lag5.png)

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)

![joint_ma_geometry_ext_curv_short_5](plots/joint_ma_geometry_ext_curv_short_5.png)
