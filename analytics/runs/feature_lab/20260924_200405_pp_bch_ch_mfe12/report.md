# Feature Lab: pp_bch_ch_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__bb_width_20` | 0.06891 | 0.0417 |
| 2 | `ma_cross_context__dist_high_w1` | 0.00772 | 0.0250 |
| 3 | `ma_cross_context__rvol_ratio_10_50` | 0.00684 | 0.0156 |
| 4 | `ma_geometry__slope_short_10` | 0.00559 | 0.0321 |
| 5 | `ma_geometry__bar_range` | 0.00547 | 0.0131 |
| 6 | `ma_geometry__slope_long_10` | 0.00459 | 0.0000 |
| 7 | `ma_geometry__dist_pct_rank_200` | 0.00455 | 0.0196 |
| 8 | `ma_cross_context__dist_low_m1` | 0.00436 | 0.0244 |
| 9 | `ma_geometry__dist_max_20` | 0.00427 | 0.0127 |
| 10 | `ma_geometry__approach_gap` | 0.00425 | 0.0454 |
| 11 | `ma_cross_context__dist_low_w2` | 0.00400 | 0.0022 |
| 12 | `ma_geometry__slope_long_3` | 0.00319 | 0.0065 |
| 13 | `ma_cross_context__cusum_align_f_s` | 0.00311 | 0.0084 |
| 14 | `ma_cross_context__bb_pos_20` | 0.00278 | 0.0275 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_10` | 4.77 ✅ |
| `ma_geometry__slope_long_3` | 4.75 ✅ |
| `ma_cross_context__bb_pos_20` | 2.80 ✅ |
| `ma_geometry__dist_max_20` | 2.14 ✅ |
| `ma_cross_context__dist_low_w2` | 1.95 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.80 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.79 ✅ |
| `ma_cross_context__dist_high_w1` | 1.77 ✅ |
| `ma_cross_context__dist_low_m1` | 1.74 ✅ |
| `ma_geometry__bar_range` | 1.70 ✅ |
| `ma_geometry__approach_gap` | 1.54 ✅ |
| `ma_cross_context__bb_width_20` | 1.43 ✅ |
| `ma_geometry__slope_short_10` | 1.14 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.06891, top_mi=0.0454, max_vif=4.77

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_dist_high_w1](plots/joint_ma_cross_context_dist_high_w1.png)

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)
