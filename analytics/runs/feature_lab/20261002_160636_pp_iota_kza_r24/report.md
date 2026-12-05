# Feature Lab: pp_iota_kza_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__atr_change_10` | 0.01580 | 0.0365 |
| 2 | `ma_cross_context__dist_high_w1` | 0.01369 | 0.0161 |
| 3 | `ma_cross_context__adx_14` | 0.01108 | 0.0331 |
| 4 | `ma_geometry__close_pos_in_bar` | 0.01008 | 0.0210 |
| 5 | `ma_cross_context__adx_slope_5` | 0.00806 | 0.0264 |
| 6 | `ma_geometry__dist_lag3` | 0.00737 | 0.0314 |
| 7 | `ma_geometry__dist_pct` | 0.00510 | 0.0360 |
| 8 | `ma_geometry__slope_long_5` | 0.00452 | 0.0082 |
| 9 | `ma_geometry__approach_gap` | 0.00437 | 0.0055 |
| 10 | `ma_cross_context__bb_width_rank_200` | 0.00366 | 0.0766 |
| 11 | `ma_cross_context__dist_low_m1` | 0.00362 | 0.0014 |
| 12 | `ma_cross_context__cusum_bars_since_s` | 0.00341 | 0.0848 |
| 13 | `ma_cross_context__rvol_ratio_10_50` | 0.00330 | 0.0193 |
| 14 | `ma_geometry_ext__ribbon_width` | 0.00267 | 0.0088 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_pct` | 2.94 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.27 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.10 ✅ |
| `ma_cross_context__adx_14` | 2.10 ✅ |
| `ma_cross_context__atr_change_10` | 2.05 ✅ |
| `ma_cross_context__dist_high_w1` | 1.78 ✅ |
| `ma_geometry__dist_lag3` | 1.70 ✅ |
| `ma_cross_context__adx_slope_5` | 1.68 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.62 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.58 ✅ |
| `ma_geometry__slope_long_5` | 1.53 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.50 ✅ |
| `ma_cross_context__dist_low_m1` | 1.15 ✅ |
| `ma_geometry__approach_gap` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01580, top_mi=0.0848, max_vif=2.94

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

![joint_ma_cross_context_adx_14](plots/joint_ma_cross_context_adx_14.png)

![joint_ma_cross_context_atr_change_10](plots/joint_ma_cross_context_atr_change_10.png)

![joint_ma_cross_context_dist_high_w1](plots/joint_ma_cross_context_dist_high_w1.png)
