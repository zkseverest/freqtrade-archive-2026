# Feature Lab: pp_iota_fa_pct36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'pct', 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_cross_context__natr_14` | 0.03156 | 3.3939 |
| 2 | `ma_geometry__upper_wick` | 0.01407 | 0.0454 |
| 3 | `ma_geometry_ext__px_above_short_frac_20` | 0.00964 | 0.0094 |
| 4 | `ma_cross_context__vol_x_adx` | 0.00862 | 0.1445 |
| 5 | `ma_cross_context__vol_rank_200` | 0.00719 | 0.1105 |
| 6 | `ma_geometry_ext__px_above_long_frac_50` | 0.00715 | 0.0438 |
| 7 | `ma_cross_context__cusum_fill_neg_f` | 0.00649 | 0.0191 |
| 8 | `ma_geometry__slope_long_20` | 0.00643 | 0.0471 |
| 9 | `ma_cross_context__parkinson_20` | 0.00571 | 1.0883 |
| 10 | `ma_cross_context__gap_low_w1_m1` | 0.00549 | 0.0408 |
| 11 | `ma_geometry__dist_min_20` | 0.00426 | 0.0341 |
| 12 | `ma_cross_context__bb_width_20` | 0.00351 | 0.4570 |
| 13 | `ma_geometry_ext__mid_vs_long` | 0.00324 | 0.0100 |
| 14 | `ma_cross_context__dist_high_w1` | 0.00242 | 0.0225 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__natr_14` | 8.10 ⚠️ |
| `ma_geometry__slope_long_20` | 6.39 ⚠️ |
| `ma_geometry__dist_min_20` | 5.96 ⚠️ |
| `ma_cross_context__parkinson_20` | 5.76 ⚠️ |
| `ma_cross_context__bb_width_20` | 4.33 ✅ |
| `ma_cross_context__vol_rank_200` | 2.64 ✅ |
| `ma_cross_context__vol_x_adx` | 2.46 ✅ |
| `ma_cross_context__dist_high_w1` | 2.42 ✅ |
| `ma_geometry_ext__px_above_long_frac_50` | 2.16 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.28 ✅ |
| `ma_geometry_ext__mid_vs_long` | 1.28 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.27 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.08 ✅ |
| `ma_geometry__upper_wick` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03156, top_mi=3.3939, max_vif=8.10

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

![joint_ma_cross_context_natr_14](plots/joint_ma_cross_context_natr_14.png)

![joint_ma_geometry_ext_px_above_short_frac_20](plots/joint_ma_geometry_ext_px_above_short_frac_20.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
