# Feature Lab: pp_iota_fa_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_geometry__body_to_range` | 0.00897 | 0.0154 |
| 2 | `ma_cross_context__vol_rank_200` | 0.00860 | 0.2009 |
| 3 | `ma_geometry_ext__px_vs_xlong` | 0.00806 | 0.0100 |
| 4 | `ma_cross_context__cusum_rate_96` | 0.00530 | 0.0870 |
| 5 | `ma_cross_context__cusum_fill_pos_f` | 0.00525 | 0.0363 |
| 6 | `ma_cross_context__cusum_align_f_s` | 0.00455 | 0.0270 |
| 7 | `ma_cross_context__vol_x_adx` | 0.00453 | 0.1095 |
| 8 | `ma_cross_context__cusum_net_f` | 0.00433 | 0.0356 |
| 9 | `ma_geometry_ext__slope_short_std_20` | 0.00416 | 0.0539 |
| 10 | `ma_cross_context__parkinson_20` | 0.00403 | 0.7371 |
| 11 | `ma_cross_context__natr_14` | 0.00313 | 0.9208 |
| 12 | `ma_cross_context__gap_low_w1_m1` | 0.00303 | 0.0315 |
| 13 | `ma_geometry__prev_state_len` | 0.00285 | 0.0057 |
| 14 | `ma_geometry__n_cross_50` | 0.00279 | 0.0122 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__parkinson_20` | 5.92 ⚠️ |
| `ma_cross_context__natr_14` | 5.82 ⚠️ |
| `ma_cross_context__cusum_fill_pos_f` | 3.91 ✅ |
| `ma_cross_context__cusum_net_f` | 3.56 ✅ |
| `ma_cross_context__vol_rank_200` | 2.75 ✅ |
| `ma_cross_context__vol_x_adx` | 2.47 ✅ |
| `ma_geometry__prev_state_len` | 1.44 ✅ |
| `ma_geometry__n_cross_50` | 1.39 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.35 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.31 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.24 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.14 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 1.13 ✅ |
| `ma_geometry__body_to_range` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00897, top_mi=0.9208, max_vif=5.92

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

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)

![joint_ma_geometry_ext_px_vs_xlong](plots/joint_ma_geometry_ext_px_vs_xlong.png)
