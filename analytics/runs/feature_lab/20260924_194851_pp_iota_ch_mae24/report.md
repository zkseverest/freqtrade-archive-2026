# Feature Lab: pp_iota_ch_mae24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 20, 'long': 100, 'kind': 'wma'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.05156 | 0.0505 |
| 2 | `ma_geometry__upper_wick` | 0.01788 | 0.0525 |
| 3 | `ma_cross_context__bars_since_high_w1` | 0.01467 | 0.0520 |
| 4 | `ma_cross_context__vol_x_adx` | 0.01024 | 0.0479 |
| 5 | `ma_geometry__slope_long_3` | 0.00773 | 0.0000 |
| 6 | `ma_geometry__dist_z_50` | 0.00761 | 0.0903 |
| 7 | `ma_cross_context__range_m1_over_w1` | 0.00733 | 0.0068 |
| 8 | `ma_geometry_ext__curv_short_5` | 0.00573 | 0.0265 |
| 9 | `ma_geometry__dist_pct_rank_200` | 0.00503 | 0.0000 |
| 10 | `ma_geometry__dist_min_20` | 0.00498 | 0.0640 |
| 11 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00451 | 0.0260 |
| 12 | `ma_geometry__approach_gap` | 0.00423 | 0.0000 |
| 13 | `ma_cross_context__cusum_fill_neg_s` | 0.00241 | 0.0148 |
| 14 | `ma_cross_context__di_plus` | 0.00224 | 0.0824 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_3` | 4.59 ✅ |
| `ma_cross_context__di_plus` | 4.25 ✅ |
| `ma_geometry_ext__curv_short_5` | 4.12 ✅ |
| `ma_geometry__dist_z_50` | 3.15 ✅ |
| `ma_geometry__dist_min_20` | 2.64 ✅ |
| `ma_cross_context__vol_x_adx` | 2.51 ✅ |
| `ma_cross_context__vol_rank_200` | 2.44 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.43 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.37 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.35 ✅ |
| `ma_geometry__approach_gap` | 1.30 ✅ |
| `ma_geometry__upper_wick` | 1.21 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.18 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.05156, top_mi=0.0903, max_vif=4.59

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
