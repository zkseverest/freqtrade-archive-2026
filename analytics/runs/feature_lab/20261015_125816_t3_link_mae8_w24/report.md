# Feature Lab: t3_link_mae8_w24

**Target:** `ma_cross_quality` {'horizon': 8, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'sma'}
**Pair:** `LINK/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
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
| 1 | `ma_cross_context__range_m1_over_w1` | 0.01064 | 0.0677 |
| 2 | `ma_cross_context__range_w1` | 0.00942 | 0.0265 |
| 3 | `ma_cross_context__dist_low_m1` | 0.00906 | 0.0074 |
| 4 | `ma_cross_context__pos_in_w2` | 0.00902 | 0.0156 |
| 5 | `ma_cross_context__cusum_rate_96` | 0.00796 | 0.0613 |
| 6 | `ma_cross_context__cusum_net_f` | 0.00760 | 0.0524 |
| 7 | `ma_cross_context__atr_ratio_7_28` | 0.00755 | 0.0106 |
| 8 | `ma_cross_context__cusum_bars_since_s` | 0.00726 | 0.0340 |
| 9 | `ma_cross_context__rvol_ratio_10_50` | 0.00703 | 0.0078 |
| 10 | `ma_cross_context__gap_high_w1_m1` | 0.00625 | 0.0121 |
| 11 | `ma_geometry__dist_min_20` | 0.00452 | 0.0000 |
| 12 | `ma_geometry__dist` | 0.00446 | 0.0000 |
| 13 | `ma_geometry_ext__ribbon_order` | 0.00434 | 0.0282 |
| 14 | `ma_cross_context__cusum_bars_since_f` | 0.00390 | 0.0059 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__range_m1_over_w1` | 9.50 ⚠️ |
| `ma_cross_context__gap_high_w1_m1` | 7.98 ⚠️ |
| `ma_cross_context__dist_low_m1` | 6.23 ⚠️ |
| `ma_cross_context__range_w1` | 4.93 ✅ |
| `ma_cross_context__pos_in_w2` | 3.66 ✅ |
| `ma_geometry__dist_min_20` | 2.67 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.57 ✅ |
| `ma_geometry_ext__ribbon_order` | 2.38 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 2.25 ✅ |
| `ma_geometry__dist` | 2.07 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.48 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.40 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.20 ✅ |
| `ma_cross_context__cusum_net_f` | 1.15 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01064, top_mi=0.0677, max_vif=9.50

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

![joint_ma_cross_context_dist_low_m1](plots/joint_ma_cross_context_dist_low_m1.png)

![joint_ma_cross_context_range_m1_over_w1](plots/joint_ma_cross_context_range_m1_over_w1.png)

![joint_ma_cross_context_range_w1](plots/joint_ma_cross_context_range_w1.png)
