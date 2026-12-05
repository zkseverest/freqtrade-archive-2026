# Feature Lab: pp_iota_fa_mae24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__vol_rank_200` | 0.02326 | 0.0311 |
| 2 | `ma_geometry_ext__slope_short_std_20` | 0.00778 | 0.0032 |
| 3 | `ma_cross_context__cusum_bars_since_s` | 0.00652 | 0.0154 |
| 4 | `ma_geometry__n_cross_100` | 0.00399 | 0.0274 |
| 5 | `ma_cross_context__cusum_fill_pos_f` | 0.00365 | 0.0011 |
| 6 | `ma_geometry__upper_wick` | 0.00346 | 0.0230 |
| 7 | `ma_cross_context__adx_rank_200` | 0.00198 | 0.0155 |
| 8 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00180 | 0.0140 |
| 9 | `ma_geometry_ext__px_vs_xlong` | 0.00170 | 0.0149 |
| 10 | `ma_cross_context__dist_high_w2` | 0.00167 | 0.0096 |
| 11 | `ma_geometry_ext__mid_vs_long` | 0.00161 | 0.0028 |
| 12 | `ma_cross_context__adx_14` | 0.00132 | 0.0173 |
| 13 | `ma_cross_context__range_m1_over_w1` | 0.00124 | 0.0235 |
| 14 | `ma_cross_context__dist_high_w1` | 0.00115 | 0.0093 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_high_w1` | 5.13 ⚠️ |
| `ma_cross_context__adx_14` | 4.70 ✅ |
| `ma_cross_context__adx_rank_200` | 4.13 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 3.27 ✅ |
| `ma_cross_context__dist_high_w2` | 2.23 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.86 ✅ |
| `ma_cross_context__vol_rank_200` | 1.59 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.28 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.24 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.11 ✅ |
| `ma_geometry__n_cross_100` | 1.10 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.08 ✅ |
| `ma_geometry_ext__mid_vs_long` | 1.04 ✅ |
| `ma_geometry__upper_wick` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02326, top_mi=0.0311, max_vif=5.13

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

![joint_ma_cross_context_cusum_bars_since_s](plots/joint_ma_cross_context_cusum_bars_since_s.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_ext_slope_short_std_20](plots/joint_ma_geometry_ext_slope_short_std_20.png)
