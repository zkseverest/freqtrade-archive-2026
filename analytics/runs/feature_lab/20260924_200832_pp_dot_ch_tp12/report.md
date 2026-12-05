# Feature Lab: pp_dot_ch_tp12

**Target:** `ma_cross_outcome` {'horizon': 12, 'sl_mult': 2.5, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **92**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__cusum_fill_pos_s` | 0.02471 | 0.0554 |
| 2 | `ma_geometry__approach_gap` | 0.01763 | 0.0132 |
| 3 | `ma_geometry__slope_short_r2_10` | 0.01232 | 0.0147 |
| 4 | `ma_geometry__slope_long_20` | 0.00592 | 0.0003 |
| 5 | `ma_geometry__dist_acc` | 0.00549 | 0.0200 |
| 6 | `ma_cross_context__di_agree_dir` | 0.00478 | 0.0003 |
| 7 | `ma_cross_context__cusum_net_s` | 0.00424 | 0.0145 |
| 8 | `ma_geometry__dist_lag5` | 0.00275 | 0.0078 |
| 9 | `ma_cross_context__dist_low_w1` | 0.00272 | 0.0011 |
| 10 | `ma_cross_context__cusum_bars_since_f` | 0.00261 | 0.0054 |
| 11 | `ma_cross_context__di_plus` | 0.00236 | 0.0068 |
| 12 | `ma_cross_context__cusum_net_f` | 0.00204 | 0.0283 |
| 13 | `ma_cross_context__adx_28` | 0.00104 | 0.0045 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_net_s` | 4.02 ✅ |
| `ma_geometry__dist_lag5` | 3.56 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 3.50 ✅ |
| `ma_cross_context__di_plus` | 2.55 ✅ |
| `ma_cross_context__dist_low_w1` | 2.32 ✅ |
| `ma_geometry__slope_long_20` | 2.17 ✅ |
| `ma_geometry__dist_acc` | 1.39 ✅ |
| `ma_cross_context__adx_28` | 1.37 ✅ |
| `ma_cross_context__cusum_net_f` | 1.30 ✅ |
| `ma_cross_context__di_agree_dir` | 1.20 ✅ |
| `ma_geometry__approach_gap` | 1.15 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.13 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.02471, top_mi=0.0554, max_vif=4.02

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

![joint_ma_cross_context_cusum_fill_pos_s](plots/joint_ma_cross_context_cusum_fill_pos_s.png)

![joint_ma_geometry_approach_gap](plots/joint_ma_geometry_approach_gap.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
