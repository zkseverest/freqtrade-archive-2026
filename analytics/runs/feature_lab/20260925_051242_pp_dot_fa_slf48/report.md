# Feature Lab: pp_dot_fa_slf48

**Target:** `ma_cross_stop_survival` {'horizon': 48, 'sl_mult': 1.5, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__dist_high_w2` | 0.01640 | 0.0222 |
| 2 | `ma_cross_context__dist_high_w1` | 0.01223 | 0.0017 |
| 3 | `ma_geometry_ext__dist_curv_10` | 0.00933 | 0.0118 |
| 4 | `ma_geometry__dist_lag3` | 0.00865 | 0.0000 |
| 5 | `ma_cross_context__adx_14` | 0.00834 | 0.0047 |
| 6 | `ma_geometry__dist_z_50` | 0.00789 | 0.0016 |
| 7 | `ma_cross_context__vol_rank_200` | 0.00693 | 0.0153 |
| 8 | `ma_cross_context__bb_width_20` | 0.00595 | 0.0069 |
| 9 | `ma_cross_context__cusum_fill_neg_s` | 0.00582 | 0.0088 |
| 10 | `ma_cross_context__adx_fast_slow` | 0.00563 | 0.0165 |
| 11 | `ma_cross_context__cusum_flips_96` | 0.00557 | 0.0220 |
| 12 | `ma_cross_context__atr_change_10` | 0.00494 | 0.0116 |
| 13 | `ma_cross_context__bars_since_low_w1` | 0.00483 | 0.0148 |
| 14 | `ma_geometry_ext__px_above_long_frac_50` | 0.00354 | 0.0111 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_above_long_frac_50` | 6.66 ⚠️ |
| `ma_geometry__dist_z_50` | 6.32 ⚠️ |
| `ma_cross_context__dist_high_w2` | 3.45 ✅ |
| `ma_geometry_ext__dist_curv_10` | 3.30 ✅ |
| `ma_geometry__dist_lag3` | 2.76 ✅ |
| `ma_cross_context__dist_high_w1` | 2.74 ✅ |
| `ma_cross_context__vol_rank_200` | 2.06 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.81 ✅ |
| `ma_cross_context__adx_14` | 1.74 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.57 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.55 ✅ |
| `ma_cross_context__atr_change_10` | 1.42 ✅ |
| `ma_cross_context__bb_width_20` | 1.34 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01640, top_mi=0.0222, max_vif=6.66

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

![joint_ma_cross_context_dist_high_w1](plots/joint_ma_cross_context_dist_high_w1.png)

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_geometry_ext_dist_curv_10](plots/joint_ma_geometry_ext_dist_curv_10.png)
