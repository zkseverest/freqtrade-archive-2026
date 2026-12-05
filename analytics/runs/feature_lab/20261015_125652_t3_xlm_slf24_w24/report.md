# Feature Lab: t3_xlm_slf24_w24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `XLM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__cusum_fill_pos_f` | 0.02184 | 0.0135 |
| 2 | `ma_cross_context__bars_since_high_w1` | 0.01627 | 0.0433 |
| 3 | `ma_cross_context__rvol_ratio_10_50` | 0.01280 | 0.0002 |
| 4 | `ma_cross_context__range_m1_over_w1` | 0.01051 | 0.0166 |
| 5 | `ma_cross_context__bars_since_low_w1` | 0.00933 | 0.0271 |
| 6 | `ma_geometry_ext__ribbon_width` | 0.00810 | 0.0000 |
| 7 | `ma_geometry_ext__xlong_slope_20` | 0.00385 | 0.0070 |
| 8 | `ma_geometry__body` | 0.00319 | 0.0205 |
| 9 | `ma_cross_context__adx_rank_200` | 0.00236 | 0.0149 |
| 10 | `ma_geometry__close_pos_in_bar` | 0.00170 | 0.0445 |
| 11 | `ma_cross_context__cusum_net_s` | 0.00127 | 0.0026 |
| 12 | `ma_cross_context__dist_high_w1` | 0.00116 | 0.0374 |
| 13 | `ma_cross_context__adx_slope_5` | 0.00100 | 0.0101 |
| 14 | `ma_cross_context__expansion_age` | 0.00057 | 0.0042 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__body` | 2.20 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.98 ✅ |
| `ma_cross_context__dist_high_w1` | 1.72 ✅ |
| `ma_cross_context__cusum_net_s` | 1.63 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.54 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.42 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.41 ✅ |
| `ma_cross_context__adx_slope_5` | 1.32 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.32 ✅ |
| `ma_cross_context__adx_rank_200` | 1.26 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.26 ✅ |
| `ma_cross_context__expansion_age` | 1.20 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.18 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02184, top_mi=0.0445, max_vif=2.20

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

![joint_ma_cross_context_bars_since_high_w1](plots/joint_ma_cross_context_bars_since_high_w1.png)

![joint_ma_cross_context_cusum_fill_pos_f](plots/joint_ma_cross_context_cusum_fill_pos_f.png)

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)
