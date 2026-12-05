# Feature Lab: t2_egld_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `EGLD/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.02339 | 0.0042 |
| 2 | `ma_geometry_ext__curv_short_5` | 0.02174 | 0.0190 |
| 3 | `ma_cross_context__gap_low_w1_m1` | 0.01395 | 0.0141 |
| 4 | `ma_geometry__bar_range` | 0.01020 | 0.0035 |
| 5 | `ma_cross_context__cusum_fill_pos_s` | 0.00968 | 0.0518 |
| 6 | `ma_cross_context__cusum_fill_neg_f` | 0.00862 | 0.0446 |
| 7 | `ma_cross_context__bb_width_20` | 0.00780 | 0.0050 |
| 8 | `ma_geometry__slope_long_5` | 0.00748 | 0.0088 |
| 9 | `ma_cross_context__dist_low_w2` | 0.00747 | 0.0185 |
| 10 | `ma_geometry__prev_state_len` | 0.00721 | 0.0015 |
| 11 | `ma_geometry__slope_short_r2_10` | 0.00703 | 0.0060 |
| 12 | `ma_cross_context__adx_change_1` | 0.00690 | 0.0161 |
| 13 | `ma_cross_context__cusum_net_s` | 0.00686 | 0.0017 |
| 14 | `ma_cross_context__adx_14` | 0.00664 | 0.0108 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_net_s` | 4.99 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 4.73 ✅ |
| `ma_cross_context__bb_width_20` | 4.35 ✅ |
| `ma_cross_context__parkinson_20` | 4.00 ✅ |
| `ma_cross_context__adx_change_1` | 1.82 ✅ |
| `ma_geometry_ext__curv_short_5` | 1.77 ✅ |
| `ma_cross_context__adx_14` | 1.65 ✅ |
| `ma_geometry__bar_range` | 1.42 ✅ |
| `ma_cross_context__dist_low_w2` | 1.38 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.36 ✅ |
| `ma_geometry__slope_long_5` | 1.36 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.21 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.20 ✅ |
| `ma_geometry__prev_state_len` | 1.19 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02339, top_mi=0.0518, max_vif=4.99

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

![joint_ma_cross_context_gap_low_w1_m1](plots/joint_ma_cross_context_gap_low_w1_m1.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_ext_curv_short_5](plots/joint_ma_geometry_ext_curv_short_5.png)
