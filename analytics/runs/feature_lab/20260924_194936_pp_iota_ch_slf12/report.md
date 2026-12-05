# Feature Lab: pp_iota_ch_slf12

**Target:** `ma_cross_stop_survival` {'horizon': 12, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 20, 'long': 100, 'kind': 'wma'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.05059 | 0.0763 |
| 2 | `ma_geometry__close_pos_in_bar` | 0.01743 | 0.0000 |
| 3 | `ma_geometry__dist_pct_rank_200` | 0.00910 | 0.0182 |
| 4 | `ma_geometry__slope_long_10` | 0.00788 | 0.0275 |
| 5 | `ma_cross_context__gap_high_w1_m1` | 0.00720 | 0.0170 |
| 6 | `ma_geometry__n_cross_50` | 0.00645 | 0.0619 |
| 7 | `ma_cross_context__cusum_fill_neg_f` | 0.00644 | 0.0401 |
| 8 | `ma_geometry__slope_long_r2_20` | 0.00455 | 0.0000 |
| 9 | `ma_cross_context__cusum_align_f_s` | 0.00375 | 0.0085 |
| 10 | `ma_geometry__body` | 0.00357 | 0.0087 |
| 11 | `ma_cross_context__pos_in_w2` | 0.00346 | 0.0090 |
| 12 | `ma_geometry__body_to_range` | 0.00315 | 0.0000 |
| 13 | `ma_geometry__slope_long_3` | 0.00255 | 0.0101 |
| 14 | `ma_geometry__dist_std_20` | 0.00255 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_3` | 5.04 ⚠️ |
| `ma_cross_context__pos_in_w2` | 3.96 ✅ |
| `ma_geometry__slope_long_10` | 3.03 ✅ |
| `ma_geometry__body` | 2.60 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 2.14 ✅ |
| `ma_geometry__close_pos_in_bar` | 2.10 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.49 ✅ |
| `ma_geometry__n_cross_50` | 1.47 ✅ |
| `ma_cross_context__vol_rank_200` | 1.32 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.29 ✅ |
| `ma_geometry__dist_std_20` | 1.27 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.17 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.11 ✅ |
| `ma_geometry__body_to_range` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.05059, top_mi=0.0763, max_vif=5.04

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

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)

![joint_ma_geometry_dist_pct_rank_200](plots/joint_ma_geometry_dist_pct_rank_200.png)
