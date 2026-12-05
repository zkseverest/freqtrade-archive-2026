# Feature Lab: t2_egld_slf36_w24

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `EGLD/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__adx_14` | 0.03226 | 0.0342 |
| 2 | `ma_cross_context__gap_low_w1_m1` | 0.01761 | 0.0307 |
| 3 | `ma_cross_context__bb_width_20` | 0.01542 | 0.0404 |
| 4 | `ma_geometry__slope_short_r2_10` | 0.01043 | 0.0333 |
| 5 | `ma_cross_context__dist_high_w2` | 0.00981 | 0.0111 |
| 6 | `ma_geometry__bar_range` | 0.00916 | 0.0122 |
| 7 | `ma_geometry__efficiency_20` | 0.00562 | 0.0000 |
| 8 | `ma_geometry__close_pos_in_bar` | 0.00493 | 0.0118 |
| 9 | `ma_cross_context__cusum_bars_since_s` | 0.00491 | 0.0276 |
| 10 | `ma_geometry_ext__dist_curv_10` | 0.00473 | 0.0092 |
| 11 | `ma_geometry__slope_short_streak` | 0.00429 | 0.0000 |
| 12 | `ma_cross_context__bars_since_high_w1` | 0.00426 | 0.0020 |
| 13 | `ma_cross_context__cusum_net_s` | 0.00322 | 0.0226 |
| 14 | `ma_geometry__dist_pct_rank_200` | 0.00316 | 0.0042 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__dist_curv_10` | 2.00 ✅ |
| `ma_cross_context__cusum_net_s` | 1.90 ✅ |
| `ma_geometry__slope_short_streak` | 1.84 ✅ |
| `ma_cross_context__dist_high_w2` | 1.60 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.56 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.49 ✅ |
| `ma_geometry__bar_range` | 1.43 ✅ |
| `ma_cross_context__adx_14` | 1.34 ✅ |
| `ma_cross_context__bb_width_20` | 1.30 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.28 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.28 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.24 ✅ |
| `ma_geometry__efficiency_20` | 1.19 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03226, top_mi=0.0404, max_vif=2.00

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

![joint_ma_cross_context_adx_14](plots/joint_ma_cross_context_adx_14.png)

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_gap_low_w1_m1](plots/joint_ma_cross_context_gap_low_w1_m1.png)
