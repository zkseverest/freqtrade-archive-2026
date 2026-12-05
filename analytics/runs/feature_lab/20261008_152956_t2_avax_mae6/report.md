# Feature Lab: t2_avax_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `AVAX/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **89**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry_ext__curv_long_10` | 0.04424 | 0.0000 |
| 2 | `ma_cross_context__cusum_fill_pos_f` | 0.02803 | 0.0030 |
| 3 | `ma_geometry_ext__ribbon_width` | 0.02041 | 0.0467 |
| 4 | `ma_geometry__body` | 0.01302 | 0.0000 |
| 5 | `ma_geometry__dist_min_20` | 0.00908 | 0.0010 |
| 6 | `ma_cross_context__bb_width_20` | 0.00781 | 0.0479 |
| 7 | `ma_geometry__dist_std_20` | 0.00777 | 0.0756 |
| 8 | `ma_cross_context__range_w1` | 0.00646 | 0.0580 |
| 9 | `ma_cross_context__cusum_net_s` | 0.00638 | 0.1122 |
| 10 | `ma_cross_context__cusum_fill_neg_s` | 0.00465 | 0.0362 |
| 11 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00451 | 0.0522 |
| 12 | `ma_cross_context__rvol_ratio_10_50` | 0.00392 | 0.0056 |
| 13 | `ma_cross_context__dist_high_w1` | 0.00392 | 0.0261 |
| 14 | `ma_cross_context__adx_14` | 0.00365 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_min_20` | 9.56 ⚠️ |
| `ma_geometry_ext__curv_long_10` | 6.84 ⚠️ |
| `ma_cross_context__cusum_net_s` | 4.72 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 3.92 ✅ |
| `ma_cross_context__dist_high_w1` | 3.81 ✅ |
| `ma_geometry__dist_std_20` | 3.70 ✅ |
| `ma_cross_context__range_w1` | 2.58 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.15 ✅ |
| `ma_cross_context__adx_14` | 2.06 ✅ |
| `ma_geometry__body` | 1.92 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.41 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.37 ✅ |
| `ma_cross_context__bb_width_20` | 1.36 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.31 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04424, top_mi=0.1122, max_vif=9.56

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

![joint_ma_cross_context_cusum_fill_pos_f](plots/joint_ma_cross_context_cusum_fill_pos_f.png)

![joint_ma_geometry_ext_curv_long_10](plots/joint_ma_geometry_ext_curv_long_10.png)

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)
