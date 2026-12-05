# Feature Lab: t2_qtum_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 1.5, 'mode': 'sl_first', 'tp_mult': 3.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `QTUM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **99**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__dist_acc` | 0.01120 | 0.0000 |
| 2 | `ma_cross_context__dist_high_m1` | 0.01092 | 0.0103 |
| 3 | `ma_cross_context__vol_x_adx` | 0.01077 | 0.0093 |
| 4 | `ma_cross_context__adx_fast_slow` | 0.00514 | 0.0145 |
| 5 | `ma_cross_context__cusum_fill_pos_f` | 0.00363 | 0.0206 |
| 6 | `ma_geometry__slope_short_10` | 0.00347 | 0.0000 |
| 7 | `ma_geometry__bar_above_long` | 0.00345 | 0.0000 |
| 8 | `ma_cross_context__dist_low_w1` | 0.00335 | 0.0083 |
| 9 | `ma_cross_context__cusum_fill_pos_s` | 0.00330 | 0.0032 |
| 10 | `ma_geometry__slope_short_streak` | 0.00188 | 0.0136 |
| 11 | `ma_cross_context__cusum_dir_agree` | 0.00143 | 0.0262 |
| 12 | `ma_geometry__dist_pct_rank_200` | 0.00105 | 0.0000 |
| 13 | `ma_geometry__dist_min_20` | 0.00095 | 0.0114 |
| 14 | `ma_cross_context__cusum_rate_96` | 0.00092 | 0.0117 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__bar_above_long` | 2.30 ✅ |
| `ma_geometry__slope_short_streak` | 1.96 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.89 ✅ |
| `ma_geometry__slope_short_10` | 1.82 ✅ |
| `ma_cross_context__dist_high_m1` | 1.44 ✅ |
| `ma_geometry__dist_min_20` | 1.44 ✅ |
| `ma_geometry__dist_acc` | 1.34 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.32 ✅ |
| `ma_cross_context__vol_x_adx` | 1.30 ✅ |
| `ma_cross_context__dist_low_w1` | 1.26 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.26 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.22 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.19 ✅ |
| `ma_cross_context__cusum_dir_agree` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01120, top_mi=0.0262, max_vif=2.30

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

![joint_ma_cross_context_dist_high_m1](plots/joint_ma_cross_context_dist_high_m1.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_dist_acc](plots/joint_ma_geometry_dist_acc.png)
