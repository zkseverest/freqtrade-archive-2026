# Feature Lab: pp_iota_ch_mae18

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 20, 'long': 100, 'kind': 'wma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_rank_200` | 0.02902 | 0.0509 |
| 2 | `ma_geometry__slope_long_3` | 0.02501 | 0.0374 |
| 3 | `ma_geometry__dist_z_50` | 0.01370 | 0.0475 |
| 4 | `ma_cross_context__bars_since_low_w1` | 0.01349 | 0.0184 |
| 5 | `ma_geometry__slope_short_streak` | 0.00946 | 0.0851 |
| 6 | `ma_geometry_ext__slope_short_std_20` | 0.00865 | 0.0382 |
| 7 | `ma_geometry__dist` | 0.00804 | 0.1056 |
| 8 | `ma_geometry_ext__curv_short_5` | 0.00783 | 0.0695 |
| 9 | `ma_geometry__dist_pct_rank_200` | 0.00774 | 0.0525 |
| 10 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00636 | 0.0097 |
| 11 | `ma_geometry__slope_long_r2_20` | 0.00572 | 0.0429 |
| 12 | `ma_geometry__close_pos_in_bar` | 0.00528 | 0.0534 |
| 13 | `ma_cross_context__cusum_flips_96` | 0.00427 | 0.0041 |
| 14 | `ma_cross_context__pos_in_m1` | 0.00324 | 0.0185 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_3` | 5.99 ⚠️ |
| `ma_geometry_ext__curv_short_5` | 4.14 ✅ |
| `ma_geometry__dist` | 3.86 ✅ |
| `ma_geometry__dist_z_50` | 3.50 ✅ |
| `ma_geometry__slope_short_streak` | 3.03 ✅ |
| `ma_cross_context__pos_in_m1` | 2.28 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.49 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.48 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.32 ✅ |
| `ma_cross_context__vol_rank_200` | 1.30 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.23 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.16 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.16 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02902, top_mi=0.1056, max_vif=5.99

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_dist_z_50](plots/joint_ma_geometry_dist_z_50.png)

![joint_ma_geometry_slope_long_3](plots/joint_ma_geometry_slope_long_3.png)
