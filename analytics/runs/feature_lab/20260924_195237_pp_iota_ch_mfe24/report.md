# Feature Lab: pp_iota_ch_mfe24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 20, 'long': 100, 'kind': 'wma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_low_m1` | 0.02580 | 0.0343 |
| 2 | `ma_geometry__dist_z_50` | 0.02217 | 0.0263 |
| 3 | `ma_cross_context__cusum_net_f` | 0.01664 | 0.0410 |
| 4 | `ma_cross_context__cusum_fill_neg_s` | 0.01306 | 0.0668 |
| 5 | `ma_cross_context__parkinson_20` | 0.01115 | 0.0103 |
| 6 | `ma_cross_context__adx_14` | 0.01079 | 0.0035 |
| 7 | `ma_cross_context__di_minus` | 0.00795 | 0.0214 |
| 8 | `ma_cross_context__bars_since_high_w1` | 0.00794 | 0.0394 |
| 9 | `ma_geometry__dist_std_20` | 0.00708 | 0.0181 |
| 10 | `ma_geometry__slope_long_3` | 0.00641 | 0.0600 |
| 11 | `ma_cross_context__atr_ratio_7_28` | 0.00617 | 0.0029 |
| 12 | `ma_cross_context__adx_change_1` | 0.00615 | 0.0962 |
| 13 | `ma_geometry__dist_max_20` | 0.00516 | 0.0000 |
| 14 | `ma_geometry__dist_pct_rank_200` | 0.00479 | 0.0174 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__di_minus` | 3.98 ✅ |
| `ma_geometry__dist_z_50` | 3.92 ✅ |
| `ma_geometry__dist_max_20` | 3.42 ✅ |
| `ma_geometry__slope_long_3` | 2.86 ✅ |
| `ma_geometry__dist_std_20` | 1.80 ✅ |
| `ma_cross_context__dist_low_m1` | 1.71 ✅ |
| `ma_cross_context__adx_14` | 1.55 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.46 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.37 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.30 ✅ |
| `ma_cross_context__adx_change_1` | 1.29 ✅ |
| `ma_cross_context__cusum_net_f` | 1.26 ✅ |
| `ma_cross_context__parkinson_20` | 1.14 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02580, top_mi=0.0962, max_vif=3.98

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

![joint_ma_cross_context_cusum_net_f](plots/joint_ma_cross_context_cusum_net_f.png)

![joint_ma_cross_context_dist_low_m1](plots/joint_ma_cross_context_dist_low_m1.png)

![joint_ma_geometry_dist_z_50](plots/joint_ma_geometry_dist_z_50.png)
