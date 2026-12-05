# Feature Lab: t2_doge_r36_w24

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.0, 'tp_mult': 8.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `DOGE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **95**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_20` | 0.01382 | 0.2705 |
| 2 | `ma_cross_context__cusum_fill_neg_s` | 0.01146 | 0.0243 |
| 3 | `ma_cross_context__cusum_bars_since_s` | 0.01050 | 0.0779 |
| 4 | `ma_geometry_ext__mid_vs_long` | 0.00957 | 0.0476 |
| 5 | `ma_cross_context__vol_rank_200` | 0.00914 | 0.0901 |
| 6 | `ma_geometry__efficiency_20` | 0.00764 | 0.0310 |
| 7 | `ma_geometry_ext__slope_rank_short_100` | 0.00680 | 0.1011 |
| 8 | `ma_geometry_ext__ribbon_width` | 0.00657 | 0.0121 |
| 9 | `ma_cross_context__vol_x_adx` | 0.00547 | 0.0736 |
| 10 | `ma_geometry_ext__dist_reg_r2_10` | 0.00467 | 0.0214 |
| 11 | `ma_geometry__px_vs_short_pct` | 0.00460 | 0.0003 |
| 12 | `ma_cross_context__gap_high_w1_m1` | 0.00457 | 0.0378 |
| 13 | `ma_cross_context__adx_rank_200` | 0.00441 | 0.0411 |
| 14 | `ma_cross_context__cusum_rate_96` | 0.00265 | 0.0612 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_x_adx` | 6.91 ⚠️ |
| `ma_geometry_ext__slope_rank_short_100` | 4.17 ✅ |
| `ma_cross_context__vol_rank_200` | 3.80 ✅ |
| `ma_cross_context__adx_rank_200` | 3.71 ✅ |
| `ma_geometry__px_vs_short_pct` | 2.38 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 2.09 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 2.02 ✅ |
| `ma_geometry_ext__mid_vs_long` | 1.83 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.68 ✅ |
| `ma_cross_context__bb_width_20` | 1.66 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.63 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.35 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.19 ✅ |
| `ma_geometry__efficiency_20` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01382, top_mi=0.2705, max_vif=6.91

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

![joint_ma_cross_context_cusum_bars_since_s](plots/joint_ma_cross_context_cusum_bars_since_s.png)

![joint_ma_cross_context_cusum_fill_neg_s](plots/joint_ma_cross_context_cusum_fill_neg_s.png)
