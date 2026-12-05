# Feature Lab: pp_hbar_kza_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__slope_long_r2_20` | 0.01525 | 0.0000 |
| 2 | `ma_geometry__dist_lag3` | 0.00708 | 0.0209 |
| 3 | `ma_cross_context__gap_low_w1_m1` | 0.00638 | 0.0064 |
| 4 | `ma_geometry__bar_above_long` | 0.00552 | 0.0031 |
| 5 | `ma_cross_context__bars_since_high_w1` | 0.00514 | 0.0214 |
| 6 | `ma_geometry__upper_wick` | 0.00401 | 0.0081 |
| 7 | `ma_cross_context__cusum_rate_96` | 0.00344 | 0.0280 |
| 8 | `ma_geometry__dist_min_20` | 0.00268 | 0.0000 |
| 9 | `ma_geometry__dist_std_20` | 0.00260 | 0.0156 |
| 10 | `ma_cross_context__range_w1` | 0.00238 | 0.0204 |
| 11 | `ma_geometry__dist_pct_rank_200` | 0.00225 | 0.0407 |
| 12 | `ma_cross_context__pos_in_w1` | 0.00212 | 0.0399 |
| 13 | `ma_cross_context__cusum_fill_neg_f` | 0.00145 | 0.0561 |
| 14 | `ma_geometry__slope_long_5` | 0.00109 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__bar_above_long` | 4.79 ✅ |
| `ma_geometry__dist_lag3` | 4.50 ✅ |
| `ma_geometry__dist_min_20` | 3.15 ✅ |
| `ma_geometry__dist_std_20` | 2.05 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.89 ✅ |
| `ma_cross_context__pos_in_w1` | 1.71 ✅ |
| `ma_cross_context__range_w1` | 1.51 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.29 ✅ |
| `ma_geometry__slope_long_5` | 1.22 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.12 ✅ |
| `ma_geometry__upper_wick` | 1.10 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.09 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.09 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01525, top_mi=0.0561, max_vif=4.79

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

![joint_ma_geometry_dist_lag3](plots/joint_ma_geometry_dist_lag3.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
