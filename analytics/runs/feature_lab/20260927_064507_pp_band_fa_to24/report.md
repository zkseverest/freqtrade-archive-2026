# Feature Lab: pp_band_fa_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__bar_range` | 0.02851 | 0.0028 |
| 2 | `ma_geometry__dist_max_20` | 0.01103 | 0.0000 |
| 3 | `ma_geometry__body` | 0.00924 | 0.0006 |
| 4 | `ma_geometry__slope_long_20` | 0.00891 | 0.0000 |
| 5 | `ma_cross_context__cusum_net_s` | 0.00883 | 0.0052 |
| 6 | `ma_cross_context__adx_rank_200` | 0.00824 | 0.0073 |
| 7 | `ma_geometry_ext__dist_reg_r2_10` | 0.00813 | 0.0083 |
| 8 | `ma_cross_context__cusum_fill_pos_s` | 0.00690 | 0.0226 |
| 9 | `ma_cross_context__adx_fast_slow` | 0.00624 | 0.0056 |
| 10 | `ma_cross_context__vol_x_adx` | 0.00601 | 0.0179 |
| 11 | `ma_cross_context__natr_14` | 0.00538 | 0.0083 |
| 12 | `ma_geometry_ext__ribbon_width` | 0.00490 | 0.0143 |
| 13 | `ma_geometry_ext__mid_vs_long` | 0.00467 | 0.0180 |
| 14 | `ma_cross_context__atr_change_10` | 0.00455 | 0.0073 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_net_s` | 5.27 ⚠️ |
| `ma_cross_context__cusum_fill_pos_s` | 4.80 ✅ |
| `ma_geometry__slope_long_20` | 4.44 ✅ |
| `ma_geometry__dist_max_20` | 3.83 ✅ |
| `ma_cross_context__adx_rank_200` | 3.14 ✅ |
| `ma_cross_context__vol_x_adx` | 3.12 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.34 ✅ |
| `ma_cross_context__atr_change_10` | 1.51 ✅ |
| `ma_cross_context__natr_14` | 1.38 ✅ |
| `ma_geometry_ext__mid_vs_long` | 1.36 ✅ |
| `ma_geometry__body` | 1.32 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.22 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.18 ✅ |
| `ma_geometry__bar_range` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02851, top_mi=0.0226, max_vif=5.27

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

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)

![joint_ma_geometry_dist_max_20](plots/joint_ma_geometry_dist_max_20.png)
