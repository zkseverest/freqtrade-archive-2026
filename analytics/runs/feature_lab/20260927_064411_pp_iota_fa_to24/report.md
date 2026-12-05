# Feature Lab: pp_iota_fa_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.01832 | 0.0099 |
| 2 | `ma_cross_context__parkinson_20` | 0.01574 | 0.0343 |
| 3 | `ma_geometry__bar_range` | 0.01458 | 0.0208 |
| 4 | `ma_cross_context__natr_14` | 0.01118 | 0.0063 |
| 5 | `ma_cross_context__gap_low_w1_m1` | 0.00835 | 0.0234 |
| 6 | `ma_geometry_ext__dist_curv_10` | 0.00814 | 0.0187 |
| 7 | `ma_geometry__close_pos_in_bar` | 0.00773 | 0.0000 |
| 8 | `ma_cross_context__adx_fast_slow` | 0.00479 | 0.0083 |
| 9 | `ma_geometry__slope_long_r2_20` | 0.00371 | 0.0257 |
| 10 | `ma_cross_context__range_m1_over_w1` | 0.00210 | 0.0316 |
| 11 | `ma_geometry_ext__slope_rank_short_100` | 0.00204 | 0.0119 |
| 12 | `ma_cross_context__dist_low_w1` | 0.00189 | 0.0106 |
| 13 | `ma_cross_context__di_agree_dir` | 0.00145 | 0.0116 |
| 14 | `ma_geometry__efficiency_20` | 0.00144 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__natr_14` | 5.90 ⚠️ |
| `ma_cross_context__parkinson_20` | 5.48 ⚠️ |
| `ma_geometry_ext__dist_curv_10` | 3.33 ✅ |
| `ma_geometry_ext__slope_rank_short_100` | 3.23 ✅ |
| `ma_cross_context__vol_rank_200` | 1.69 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.59 ✅ |
| `ma_cross_context__dist_low_w1` | 1.45 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.33 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.23 ✅ |
| `ma_cross_context__di_agree_dir` | 1.22 ✅ |
| `ma_geometry__bar_range` | 1.18 ✅ |
| `ma_geometry__efficiency_20` | 1.12 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.11 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01832, top_mi=0.0343, max_vif=5.90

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)
