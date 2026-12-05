# Feature Lab: t2_qtum_r24_w24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 3.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `QTUM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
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
| 1 | `ma_cross_context__cusum_net_s` | 0.01093 | 0.0112 |
| 2 | `ma_geometry__upper_wick` | 0.00849 | 0.0314 |
| 3 | `ma_cross_context__range_m1_over_w1` | 0.00816 | 0.0848 |
| 4 | `ma_cross_context__cusum_align_f_s` | 0.00814 | 0.0116 |
| 5 | `ma_cross_context__cusum_bars_since_f` | 0.00783 | 0.0455 |
| 6 | `ma_geometry__dist_acc` | 0.00708 | 0.0149 |
| 7 | `ma_cross_context__adx_14` | 0.00698 | 0.0099 |
| 8 | `ma_geometry__lower_wick` | 0.00629 | 0.0590 |
| 9 | `ma_cross_context__pos_in_w2` | 0.00575 | 0.0055 |
| 10 | `ma_cross_context__cusum_fill_neg_f` | 0.00409 | 0.0065 |
| 11 | `ma_cross_context__vol_x_adx` | 0.00378 | 0.0774 |
| 12 | `ma_cross_context__adx_28` | 0.00370 | 0.0431 |
| 13 | `ma_cross_context__pos_in_m1` | 0.00288 | 0.0400 |
| 14 | `ma_geometry__prev_state_len` | 0.00275 | 0.0140 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__adx_14` | 4.01 ✅ |
| `ma_cross_context__pos_in_m1` | 2.81 ✅ |
| `ma_cross_context__pos_in_w2` | 2.76 ✅ |
| `ma_cross_context__adx_28` | 2.55 ✅ |
| `ma_cross_context__vol_x_adx` | 2.48 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.74 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.51 ✅ |
| `ma_cross_context__cusum_net_s` | 1.43 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.36 ✅ |
| `ma_geometry__dist_acc` | 1.36 ✅ |
| `ma_geometry__prev_state_len` | 1.17 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.09 ✅ |
| `ma_geometry__lower_wick` | 1.07 ✅ |
| `ma_geometry__upper_wick` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01093, top_mi=0.0848, max_vif=4.01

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

![joint_ma_cross_context_cusum_net_s](plots/joint_ma_cross_context_cusum_net_s.png)

![joint_ma_cross_context_range_m1_over_w1](plots/joint_ma_cross_context_range_m1_over_w1.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
