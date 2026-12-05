# Feature Lab: t3_atom_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.5, 'tp_mult': 3.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 40, 'kind': 'sma'}
**Pair:** `ATOM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__adx_slope_5` | 0.01604 | 0.0224 |
| 2 | `ma_cross_context__cusum_rate_96` | 0.00973 | 0.0583 |
| 3 | `ma_cross_context__bb_width_rank_200` | 0.00905 | 0.0932 |
| 4 | `ma_cross_context__vol_rank_200` | 0.00702 | 0.1928 |
| 5 | `ma_cross_context__dist_low_w2` | 0.00676 | 0.0396 |
| 6 | `ma_cross_context__range_m1_over_w1` | 0.00604 | 0.0647 |
| 7 | `ma_cross_context__pos_in_w2` | 0.00468 | 0.0475 |
| 8 | `ma_cross_context__cusum_fill_pos_s` | 0.00438 | 0.0617 |
| 9 | `ma_geometry__slope_short_r2_10` | 0.00404 | 0.0288 |
| 10 | `ma_cross_context__adx_14` | 0.00314 | 0.0010 |
| 11 | `ma_cross_context__cusum_fill_pos_f` | 0.00295 | 0.0279 |
| 12 | `ma_geometry__prev_state_len` | 0.00246 | 0.0335 |
| 13 | `ma_cross_context__bars_since_low_w1` | 0.00221 | 0.0370 |
| 14 | `ma_geometry__n_cross_100` | 0.00158 | 0.0007 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_rank_200` | 2.83 ✅ |
| `ma_cross_context__dist_low_w2` | 2.51 ✅ |
| `ma_cross_context__vol_rank_200` | 2.36 ✅ |
| `ma_cross_context__pos_in_w2` | 2.30 ✅ |
| `ma_geometry__prev_state_len` | 1.54 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.50 ✅ |
| `ma_cross_context__adx_14` | 1.46 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.44 ✅ |
| `ma_geometry__n_cross_100` | 1.37 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.36 ✅ |
| `ma_cross_context__adx_slope_5` | 1.27 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.24 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.21 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.17 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01604, top_mi=0.1928, max_vif=2.83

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

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_cross_context_cusum_rate_96](plots/joint_ma_cross_context_cusum_rate_96.png)
