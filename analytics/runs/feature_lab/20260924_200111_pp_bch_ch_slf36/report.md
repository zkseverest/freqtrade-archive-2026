# Feature Lab: pp_bch_ch_slf36

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **REWORK**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__bar_range` | 0.00461 | 0.0087 |
| 2 | `ma_cross_context__vol_x_adx` | 0.00450 | 0.0097 |
| 3 | `ma_cross_context__bb_pos_20` | 0.00445 | 0.0075 |
| 4 | `ma_cross_context__cusum_fill_pos_s` | 0.00423 | 0.0086 |
| 5 | `ma_geometry__efficiency_20` | 0.00415 | 0.0065 |
| 6 | `ma_geometry__dist_std_20` | 0.00379 | 0.0000 |
| 7 | `ma_cross_context__atr_ratio_7_28` | 0.00367 | 0.0144 |
| 8 | `ma_geometry__upper_wick` | 0.00299 | 0.0000 |
| 9 | `ma_cross_context__adx_slope_5` | 0.00297 | 0.0013 |
| 10 | `ma_geometry__dist_pct_rank_200` | 0.00270 | 0.0208 |
| 11 | `ma_cross_context__cusum_rate_96` | 0.00239 | 0.0165 |
| 12 | `ma_cross_context__dist_high_m1` | 0.00231 | 0.0263 |
| 13 | `ma_geometry__dist_min_20` | 0.00208 | 0.0182 |
| 14 | `ma_cross_context__range_w1` | 0.00194 | 0.0023 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_std_20` | 1.84 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.70 ✅ |
| `ma_geometry__bar_range` | 1.70 ✅ |
| `ma_geometry__dist_min_20` | 1.66 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.59 ✅ |
| `ma_cross_context__bb_pos_20` | 1.58 ✅ |
| `ma_cross_context__range_w1` | 1.49 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.42 ✅ |
| `ma_cross_context__vol_x_adx` | 1.41 ✅ |
| `ma_cross_context__dist_high_m1` | 1.39 ✅ |
| `ma_geometry__upper_wick` | 1.29 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.19 ✅ |
| `ma_geometry__efficiency_20` | 1.19 ✅ |
| `ma_cross_context__adx_slope_5` | 1.12 ✅ |

## Decision

**REWORK** — final=14, top_perm=0.00461, top_mi=0.0263, max_vif=1.84

**Next steps:**
- Добавить группу фич (microstructure / regime / derivatives)
- Снизить corr_threshold до 0.90 для большего разнообразия
- Увеличить mi_top_n до 50
- Попробовать use_reduced=false (сырые фичи без PCA)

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

![joint_ma_cross_context_bb_pos_20](plots/joint_ma_cross_context_bb_pos_20.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)
