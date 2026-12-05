# Feature Lab: pp_iota_ch_pct24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'pct', 'short': 20, 'long': 100, 'kind': 'wma'}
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
| 1 | `ma_cross_context__cusum_net_f` | 0.04867 | 0.1271 |
| 2 | `ma_cross_context__atr_ratio_7_28` | 0.02533 | 0.0222 |
| 3 | `ma_cross_context__bars_since_high_w1` | 0.02242 | 0.0841 |
| 4 | `ma_cross_context__adx_change_1` | 0.01918 | 0.0952 |
| 5 | `ma_cross_context__cusum_fill_pos_f` | 0.01881 | 0.0359 |
| 6 | `ma_cross_context__bb_width_20` | 0.01856 | 0.0777 |
| 7 | `ma_geometry__slope_long_3` | 0.01270 | 0.0000 |
| 8 | `ma_geometry__dist_lag5` | 0.01020 | 0.1011 |
| 9 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00939 | 0.0261 |
| 10 | `ma_cross_context__dist_high_w1` | 0.00680 | 0.0591 |
| 11 | `ma_geometry__n_cross_100` | 0.00339 | 0.0429 |
| 12 | `ma_cross_context__range_m1_over_w1` | 0.00306 | 0.0104 |
| 13 | `ma_cross_context__adx_fast_slow` | 0.00200 | 0.0197 |
| 14 | `ma_cross_context__squeeze_age` | 0.00145 | 0.0015 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_high_w1` | 3.20 ✅ |
| `ma_cross_context__cusum_net_f` | 3.05 ✅ |
| `ma_geometry__dist_lag5` | 2.95 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 2.89 ✅ |
| `ma_geometry__slope_long_3` | 1.62 ✅ |
| `ma_cross_context__bb_width_20` | 1.55 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.54 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.41 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.40 ✅ |
| `ma_cross_context__adx_change_1` | 1.40 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.30 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.26 ✅ |
| `ma_cross_context__squeeze_age` | 1.25 ✅ |
| `ma_geometry__n_cross_100` | 1.22 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04867, top_mi=0.1271, max_vif=3.20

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

![joint_ma_cross_context_bars_since_high_w1](plots/joint_ma_cross_context_bars_since_high_w1.png)

![joint_ma_cross_context_cusum_net_f](plots/joint_ma_cross_context_cusum_net_f.png)
