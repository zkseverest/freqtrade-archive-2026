# Feature Lab: t2_aave_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `AAVE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__rvol_ratio_10_50` | 0.02354 | 0.0160 |
| 2 | `ma_cross_context__cusum_fill_neg_s` | 0.00923 | 0.0377 |
| 3 | `ma_cross_context__cusum_flips_96` | 0.00815 | 0.0565 |
| 4 | `ma_geometry__dist_std_20` | 0.00656 | 0.0167 |
| 5 | `ma_cross_context__bb_width_20` | 0.00615 | 0.0031 |
| 6 | `ma_cross_context__bars_since_low_w1` | 0.00540 | 0.0342 |
| 7 | `ma_geometry__dist_pct_rank_200` | 0.00505 | 0.0000 |
| 8 | `ma_geometry__slope_short_streak` | 0.00356 | 0.0000 |
| 9 | `ma_geometry__approach_gap` | 0.00349 | 0.0801 |
| 10 | `ma_geometry__slope_short_r2_10` | 0.00329 | 0.0307 |
| 11 | `ma_cross_context__gap_low_w1_m1` | 0.00312 | 0.0150 |
| 12 | `ma_cross_context__adx_slope_5` | 0.00277 | 0.0579 |
| 13 | `ma_geometry_ext__slope_rank_short_100` | 0.00254 | 0.0000 |
| 14 | `ma_geometry__slope_long_5` | 0.00246 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__slope_rank_short_100` | 2.80 ✅ |
| `ma_geometry__slope_short_streak` | 2.52 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.67 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.66 ✅ |
| `ma_geometry__dist_std_20` | 1.57 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.47 ✅ |
| `ma_cross_context__bb_width_20` | 1.47 ✅ |
| `ma_geometry__slope_long_5` | 1.47 ✅ |
| `ma_cross_context__adx_slope_5` | 1.33 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.30 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.23 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.23 ✅ |
| `ma_geometry__approach_gap` | 1.16 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02354, top_mi=0.0801, max_vif=2.80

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

![joint_ma_cross_context_cusum_fill_neg_s](plots/joint_ma_cross_context_cusum_fill_neg_s.png)

![joint_ma_cross_context_cusum_flips_96](plots/joint_ma_cross_context_cusum_flips_96.png)

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)
