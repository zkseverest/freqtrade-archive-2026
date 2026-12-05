# Feature Lab: t3_1000shib_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 8, 'long': 34, 'kind': 'sma'}
**Pair:** `1000SHIB/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.01263 | 0.0065 |
| 2 | `ma_cross_context__bb_width_20` | 0.00885 | 0.0136 |
| 3 | `ma_geometry_ext__ribbon_width` | 0.00875 | 0.0215 |
| 4 | `ma_cross_context__vol_rank_200` | 0.00668 | 0.0082 |
| 5 | `ma_geometry_ext__px_vs_mid` | 0.00645 | 0.0220 |
| 6 | `ma_cross_context__dist_low_m1` | 0.00632 | 0.0052 |
| 7 | `ma_geometry__dist_std_20` | 0.00494 | 0.0189 |
| 8 | `ma_geometry__px_vs_long_pct` | 0.00470 | 0.0041 |
| 9 | `ma_geometry__upper_wick` | 0.00382 | 0.0326 |
| 10 | `ma_cross_context__adx_14` | 0.00330 | 0.0062 |
| 11 | `ma_cross_context__bars_since_high_w1` | 0.00319 | 0.0063 |
| 12 | `ma_cross_context__gap_high_w1_m1` | 0.00225 | 0.0368 |
| 13 | `ma_cross_context__cusum_align_f_s` | 0.00174 | 0.0092 |
| 14 | `ma_cross_context__cusum_fill_neg_f` | 0.00172 | 0.0141 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 6.33 ⚠️ |
| `ma_cross_context__parkinson_20` | 6.17 ⚠️ |
| `ma_geometry_ext__px_vs_mid` | 4.45 ✅ |
| `ma_geometry__px_vs_long_pct` | 4.35 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.32 ✅ |
| `ma_cross_context__vol_rank_200` | 2.08 ✅ |
| `ma_geometry__dist_std_20` | 1.89 ✅ |
| `ma_cross_context__adx_14` | 1.86 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.37 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.31 ✅ |
| `ma_cross_context__dist_low_m1` | 1.19 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.16 ✅ |
| `ma_geometry__upper_wick` | 1.07 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01263, top_mi=0.0368, max_vif=6.33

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)
