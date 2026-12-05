# Feature Lab: pp_near_ch_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__close_pos_in_bar` | 0.01868 | 0.0109 |
| 2 | `ma_cross_context__range_m1_over_w1` | 0.01312 | 0.0135 |
| 3 | `ma_geometry_ext__ribbon_width` | 0.01266 | 0.0053 |
| 4 | `ma_cross_context__dist_low_w2` | 0.01155 | 0.0419 |
| 5 | `ma_geometry_ext__slope_short_std_20` | 0.00794 | 0.0066 |
| 6 | `ma_cross_context__vol_x_adx` | 0.00730 | 0.0430 |
| 7 | `ma_cross_context__bb_width_rank_200` | 0.00702 | 0.0385 |
| 8 | `ma_cross_context__adx_14` | 0.00424 | 0.0220 |
| 9 | `ma_cross_context__cusum_fill_neg_s` | 0.00280 | 0.0156 |
| 10 | `ma_geometry__n_cross_100` | 0.00261 | 0.0388 |
| 11 | `ma_geometry__approach_gap` | 0.00214 | 0.0088 |
| 12 | `ma_cross_context__dist_low_m1` | 0.00200 | 0.0333 |
| 13 | `ma_geometry__dist_max_20` | 0.00188 | 0.0000 |
| 14 | `ma_cross_context__adx_fast_slow` | 0.00186 | 0.0188 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_x_adx` | 2.99 ✅ |
| `ma_cross_context__adx_14` | 2.79 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.59 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.12 ✅ |
| `ma_cross_context__dist_low_w2` | 1.99 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.93 ✅ |
| `ma_cross_context__dist_low_m1` | 1.69 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.66 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.47 ✅ |
| `ma_geometry__dist_max_20` | 1.37 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.36 ✅ |
| `ma_geometry__n_cross_100` | 1.34 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.30 ✅ |
| `ma_geometry__approach_gap` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01868, top_mi=0.0430, max_vif=2.99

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

![joint_ma_cross_context_range_m1_over_w1](plots/joint_ma_cross_context_range_m1_over_w1.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)
