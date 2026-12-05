# Feature Lab: t2_avax_mae24_w24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `AVAX/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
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
| 1 | `ma_cross_context__cusum_fill_pos_f` | 0.02580 | 0.0320 |
| 2 | `ma_geometry__dist_std_20` | 0.02160 | 0.0020 |
| 3 | `ma_cross_context__bars_since_low_w1` | 0.01646 | 0.0318 |
| 4 | `ma_cross_context__atr_change_10` | 0.01586 | 0.0000 |
| 5 | `ma_geometry__upper_wick` | 0.01425 | 0.0000 |
| 6 | `ma_geometry_ext__px_above_short_frac_20` | 0.01375 | 0.0355 |
| 7 | `ma_geometry__bar_range` | 0.01230 | 0.0350 |
| 8 | `ma_cross_context__cusum_net_f` | 0.00968 | 0.0676 |
| 9 | `ma_geometry_ext__atr_vs_dist` | 0.00788 | 0.0584 |
| 10 | `ma_geometry__approach_gap` | 0.00615 | 0.0000 |
| 11 | `ma_geometry__close_pos_in_bar` | 0.00595 | 0.0161 |
| 12 | `ma_cross_context__parkinson_20` | 0.00541 | 0.0311 |
| 13 | `ma_geometry__dist_max_20` | 0.00539 | 0.0477 |
| 14 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00451 | 0.0196 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_net_f` | 3.36 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 3.36 ✅ |
| `ma_geometry__dist_max_20` | 2.45 ✅ |
| `ma_geometry__bar_range` | 2.30 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.83 ✅ |
| `ma_geometry__approach_gap` | 1.64 ✅ |
| `ma_geometry__dist_std_20` | 1.57 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.56 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.42 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.41 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.34 ✅ |
| `ma_cross_context__atr_change_10` | 1.33 ✅ |
| `ma_geometry__upper_wick` | 1.25 ✅ |
| `ma_cross_context__parkinson_20` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02580, top_mi=0.0676, max_vif=3.36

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

![joint_ma_cross_context_bars_since_low_w1](plots/joint_ma_cross_context_bars_since_low_w1.png)

![joint_ma_cross_context_cusum_fill_pos_f](plots/joint_ma_cross_context_cusum_fill_pos_f.png)

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)
