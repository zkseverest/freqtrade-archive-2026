# Feature Lab: pp_near_fa_r48

**Target:** `ma_cross_outcome` {'horizon': 48, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **97**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry_ext__px_above_short_frac_20` | 0.01003 | 0.0723 |
| 2 | `ma_cross_context__vol_rank_200` | 0.00794 | 0.2307 |
| 3 | `ma_cross_context__adx_change_1` | 0.00740 | 0.0160 |
| 4 | `ma_geometry__slope_long_20` | 0.00607 | 0.0061 |
| 5 | `ma_cross_context__adx_28` | 0.00512 | 0.0159 |
| 6 | `ma_cross_context__range_m1_over_w1` | 0.00499 | 0.1227 |
| 7 | `ma_geometry__body_to_range` | 0.00430 | 0.0109 |
| 8 | `ma_cross_context__cusum_net_s` | 0.00411 | 0.0301 |
| 9 | `ma_cross_context__rvol_ratio_10_50` | 0.00397 | 0.0529 |
| 10 | `ma_geometry_ext__px_above_long_frac_50` | 0.00380 | 0.0095 |
| 11 | `ma_geometry_ext__mid_vs_long` | 0.00329 | 0.0187 |
| 12 | `ma_geometry__dist_z_50` | 0.00251 | 0.0076 |
| 13 | `ma_cross_context__cusum_rate_96` | 0.00247 | 0.1105 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_above_long_frac_50` | 5.71 ⚠️ |
| `ma_geometry__dist_z_50` | 5.66 ⚠️ |
| `ma_geometry__slope_long_20` | 2.67 ✅ |
| `ma_cross_context__vol_rank_200` | 1.81 ✅ |
| `ma_cross_context__cusum_net_s` | 1.62 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.55 ✅ |
| `ma_cross_context__adx_28` | 1.35 ✅ |
| `ma_geometry_ext__mid_vs_long` | 1.33 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.33 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.28 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.22 ✅ |
| `ma_cross_context__adx_change_1` | 1.17 ✅ |
| `ma_geometry__body_to_range` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01003, top_mi=0.2307, max_vif=5.71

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

![joint_ma_cross_context_adx_change_1](plots/joint_ma_cross_context_adx_change_1.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_ext_px_above_short_frac_20](plots/joint_ma_geometry_ext_px_above_short_frac_20.png)
