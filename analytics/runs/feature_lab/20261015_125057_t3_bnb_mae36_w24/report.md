# Feature Lab: t3_bnb_mae36_w24

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `BNB/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **89**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.02596 | 0.0052 |
| 2 | `ma_cross_context__vol_rank_200` | 0.02051 | 0.0748 |
| 3 | `ma_cross_context__bb_width_20` | 0.01446 | 0.0197 |
| 4 | `ma_cross_context__range_m1_over_w1` | 0.01198 | 0.0073 |
| 5 | `ma_cross_context__vol_x_adx` | 0.00898 | 0.0425 |
| 6 | `ma_cross_context__cusum_flips_96` | 0.00796 | 0.0282 |
| 7 | `ma_geometry__slope_short_streak` | 0.00722 | 0.0626 |
| 8 | `ma_geometry__lower_wick` | 0.00647 | 0.0000 |
| 9 | `ma_cross_context__dist_high_w1` | 0.00640 | 0.0222 |
| 10 | `ma_geometry_ext__ribbon_width` | 0.00509 | 0.0059 |
| 11 | `ma_geometry__upper_wick` | 0.00486 | 0.0035 |
| 12 | `ma_cross_context__cusum_fill_pos_f` | 0.00485 | 0.0320 |
| 13 | `ma_cross_context__bars_since_high_w1` | 0.00468 | 0.0064 |
| 14 | `ma_cross_context__cusum_net_s` | 0.00440 | 0.0251 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 6.36 ⚠️ |
| `ma_cross_context__parkinson_20` | 6.24 ⚠️ |
| `ma_cross_context__vol_rank_200` | 3.24 ✅ |
| `ma_cross_context__vol_x_adx` | 2.41 ✅ |
| `ma_cross_context__cusum_net_s` | 1.69 ✅ |
| `ma_geometry__slope_short_streak` | 1.59 ✅ |
| `ma_cross_context__dist_high_w1` | 1.51 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.51 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.46 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.45 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.24 ✅ |
| `ma_geometry__lower_wick` | 1.19 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.18 ✅ |
| `ma_geometry__upper_wick` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02596, top_mi=0.0748, max_vif=6.36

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
