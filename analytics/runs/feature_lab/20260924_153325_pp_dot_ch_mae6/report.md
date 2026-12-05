# Feature Lab: pp_dot_ch_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **92**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__cusum_fill_pos_s` | 0.03758 | 0.0591 |
| 2 | `ma_cross_context__adx_slope_5` | 0.02979 | 0.0366 |
| 3 | `ma_cross_context__di_plus` | 0.01158 | 0.0238 |
| 4 | `ma_geometry_ext__ribbon_order` | 0.01154 | 0.0808 |
| 5 | `ma_geometry__bar_range` | 0.00869 | 0.0481 |
| 6 | `ma_geometry__dist_acc` | 0.00696 | 0.0325 |
| 7 | `ma_cross_context__range_w1` | 0.00687 | 0.0240 |
| 8 | `ma_geometry__dist_pct_rank_200` | 0.00645 | 0.0000 |
| 9 | `ma_geometry_ext__atr_vs_dist` | 0.00620 | 0.0320 |
| 10 | `ma_geometry__dist_lag5` | 0.00594 | 0.0296 |
| 11 | `ma_geometry__prev_state_len` | 0.00483 | 0.0708 |
| 12 | `ma_geometry__approach_gap` | 0.00441 | 0.0107 |
| 13 | `ma_cross_context__dist_low_w2` | 0.00387 | 0.0016 |
| 14 | `ma_cross_context__rvol_ratio_10_50` | 0.00383 | 0.0800 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__di_plus` | 2.66 ✅ |
| `ma_geometry__dist_lag5` | 2.45 ✅ |
| `ma_cross_context__dist_low_w2` | 1.93 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.88 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.67 ✅ |
| `ma_cross_context__range_w1` | 1.62 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.56 ✅ |
| `ma_geometry__approach_gap` | 1.46 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.41 ✅ |
| `ma_cross_context__adx_slope_5` | 1.40 ✅ |
| `ma_geometry_ext__ribbon_order` | 1.38 ✅ |
| `ma_geometry__dist_acc` | 1.33 ✅ |
| `ma_geometry__prev_state_len` | 1.25 ✅ |
| `ma_geometry__bar_range` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03758, top_mi=0.0808, max_vif=2.66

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

![joint_ma_cross_context_adx_slope_5](plots/joint_ma_cross_context_adx_slope_5.png)

![joint_ma_cross_context_cusum_fill_pos_s](plots/joint_ma_cross_context_cusum_fill_pos_s.png)

![joint_ma_cross_context_di_plus](plots/joint_ma_cross_context_di_plus.png)
