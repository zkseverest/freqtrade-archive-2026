# Feature Lab: zec4_e520_mae_h6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `ZEC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_high_w2` | 0.01272 | 0.0084 |
| 2 | `ma_cross_context__range_w1` | 0.01081 | 0.0123 |
| 3 | `ma_cross_context__atr_ratio_7_28` | 0.00934 | 0.0337 |
| 4 | `ma_geometry__dist_lag1` | 0.00857 | 0.0292 |
| 5 | `ma_cross_context__vol_rank_200` | 0.00825 | 0.0315 |
| 6 | `ma_cross_context__vol_x_adx` | 0.00471 | 0.0002 |
| 7 | `ma_geometry__px_vs_long_pct` | 0.00380 | 0.0000 |
| 8 | `ma_geometry__body` | 0.00286 | 0.0000 |
| 9 | `ma_geometry__dist_max_20` | 0.00262 | 0.0000 |
| 10 | `ma_geometry__dist_std_20` | 0.00235 | 0.0168 |
| 11 | `ma_cross_context__cusum_net_s` | 0.00233 | 0.0057 |
| 12 | `ma_cross_context__adx_slope_5` | 0.00205 | 0.0066 |
| 13 | `ma_geometry_ext__px_above_short_frac_20` | 0.00154 | 0.0027 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__body` | 4.10 ✅ |
| `ma_geometry__px_vs_long_pct` | 3.28 ✅ |
| `ma_geometry__dist_lag1` | 3.12 ✅ |
| `ma_cross_context__vol_rank_200` | 2.42 ✅ |
| `ma_cross_context__vol_x_adx` | 2.28 ✅ |
| `ma_cross_context__cusum_net_s` | 2.20 ✅ |
| `ma_geometry__dist_std_20` | 2.13 ✅ |
| `ma_cross_context__range_w1` | 2.05 ✅ |
| `ma_geometry__dist_max_20` | 2.01 ✅ |
| `ma_cross_context__dist_high_w2` | 1.80 ✅ |
| `ma_cross_context__adx_slope_5` | 1.48 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.39 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.15 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01272, top_mi=0.0337, max_vif=4.10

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

![joint_ma_cross_context_atr_ratio_7_28](plots/joint_ma_cross_context_atr_ratio_7_28.png)

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_cross_context_range_w1](plots/joint_ma_cross_context_range_w1.png)
