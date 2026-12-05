# Feature Lab: fn_AVAX_sl14

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.0, 'mode': 'margin', 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `AVAX/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__adx_slope_5` | 0.04064 | 0.0000 |
| 2 | `ma_cross_context__cusum_fill_pos_f` | 0.02828 | 0.0682 |
| 3 | `ma_cross_context__cusum_net_f` | 0.01494 | 0.0190 |
| 4 | `ma_cross_context__dist_high_w2` | 0.00895 | 0.0052 |
| 5 | `ma_geometry__dist_pct_rank_200` | 0.00875 | 0.0133 |
| 6 | `ma_geometry__bar_range` | 0.00829 | 0.0245 |
| 7 | `ma_geometry_ext__px_above_short_frac_20` | 0.00781 | 0.0349 |
| 8 | `ma_cross_context__atr_ratio_7_28` | 0.00592 | 0.0000 |
| 9 | `ma_geometry__lower_wick` | 0.00582 | 0.0278 |
| 10 | `ma_geometry__approach_gap` | 0.00494 | 0.0000 |
| 11 | `ma_geometry__dist_std_20` | 0.00419 | 0.0000 |
| 12 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00407 | 0.0249 |
| 13 | `ma_geometry__close_pos_in_bar` | 0.00390 | 0.0201 |
| 14 | `ma_geometry__slope_long_10` | 0.00362 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_net_f` | 3.25 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 3.17 ✅ |
| `ma_geometry__bar_range` | 2.11 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.65 ✅ |
| `ma_geometry__approach_gap` | 1.59 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.45 ✅ |
| `ma_cross_context__dist_high_w2` | 1.44 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.37 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.35 ✅ |
| `ma_geometry__lower_wick` | 1.34 ✅ |
| `ma_geometry__slope_long_10` | 1.31 ✅ |
| `ma_geometry__dist_std_20` | 1.29 ✅ |
| `ma_cross_context__adx_slope_5` | 1.27 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.20 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04064, top_mi=0.0682, max_vif=3.25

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

![joint_ma_cross_context_adx_slope_5](plots/joint_ma_cross_context_adx_slope_5.png)

![joint_ma_cross_context_cusum_fill_pos_f](plots/joint_ma_cross_context_cusum_fill_pos_f.png)

![joint_ma_cross_context_cusum_net_f](plots/joint_ma_cross_context_cusum_net_f.png)
