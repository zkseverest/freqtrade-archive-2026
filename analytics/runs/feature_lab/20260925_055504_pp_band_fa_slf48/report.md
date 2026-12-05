# Feature Lab: pp_band_fa_slf48

**Target:** `ma_cross_stop_survival` {'horizon': 48, 'sl_mult': 1.5, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__bar_range` | 0.01891 | 0.0000 |
| 2 | `ma_geometry__slope_short_10` | 0.00999 | 0.0047 |
| 3 | `ma_cross_context__adx_fast_slow` | 0.00833 | 0.0130 |
| 4 | `ma_cross_context__vol_rank_200` | 0.00708 | 0.0036 |
| 5 | `ma_geometry__dist` | 0.00652 | 0.0000 |
| 6 | `ma_geometry__dist_max_20` | 0.00628 | 0.0000 |
| 7 | `ma_cross_context__bb_width_20` | 0.00517 | 0.0047 |
| 8 | `ma_geometry__lower_wick` | 0.00452 | 0.0000 |
| 9 | `ma_cross_context__dist_high_w2` | 0.00377 | 0.0022 |
| 10 | `ma_cross_context__atr_ratio_7_28` | 0.00358 | 0.0096 |
| 11 | `ma_geometry_ext__px_vs_xlong` | 0.00311 | 0.0140 |
| 12 | `ma_cross_context__cusum_bars_since_s` | 0.00278 | 0.0081 |
| 13 | `ma_geometry__dist_pct_rank_200` | 0.00220 | 0.0090 |
| 14 | `ma_geometry__approach_gap` | 0.00218 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 3.04 ✅ |
| `ma_geometry__dist` | 2.30 ✅ |
| `ma_geometry__dist_max_20` | 2.06 ✅ |
| `ma_cross_context__dist_high_w2` | 1.94 ✅ |
| `ma_cross_context__vol_rank_200` | 1.75 ✅ |
| `ma_cross_context__bb_width_20` | 1.64 ✅ |
| `ma_geometry__slope_short_10` | 1.62 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.53 ✅ |
| `ma_geometry__bar_range` | 1.50 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.50 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.48 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.30 ✅ |
| `ma_geometry__lower_wick` | 1.27 ✅ |
| `ma_geometry__approach_gap` | 1.26 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01891, top_mi=0.0140, max_vif=3.04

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

![joint_ma_cross_context_adx_fast_slow](plots/joint_ma_cross_context_adx_fast_slow.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_slope_short_10](plots/joint_ma_geometry_slope_short_10.png)
