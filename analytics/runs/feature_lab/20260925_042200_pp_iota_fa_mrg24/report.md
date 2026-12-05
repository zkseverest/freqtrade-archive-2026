# Feature Lab: pp_iota_fa_mrg24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 1.5, 'mode': 'margin', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.03543 | 0.0334 |
| 2 | `ma_cross_context__cusum_bars_since_s` | 0.00778 | 0.0150 |
| 3 | `ma_geometry__close_pos_in_bar` | 0.00657 | 0.0000 |
| 4 | `ma_geometry__slope_short_r2_10` | 0.00622 | 0.0000 |
| 5 | `ma_cross_context__adx_slope_5` | 0.00614 | 0.0167 |
| 6 | `ma_cross_context__natr_14` | 0.00406 | 0.0151 |
| 7 | `ma_cross_context__di_ratio` | 0.00387 | 0.0057 |
| 8 | `ma_cross_context__gap_low_w1_m1` | 0.00357 | 0.0613 |
| 9 | `ma_geometry__n_cross_100` | 0.00345 | 0.0273 |
| 10 | `ma_geometry__upper_wick` | 0.00314 | 0.0178 |
| 11 | `ma_geometry_ext__slope_short_std_20` | 0.00257 | 0.0049 |
| 12 | `ma_geometry_ext__px_vs_xlong` | 0.00218 | 0.0098 |
| 13 | `ma_cross_context__adx_rank_200` | 0.00197 | 0.0130 |
| 14 | `ma_geometry__slope_long_20` | 0.00158 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 7.41 ⚠️ |
| `ma_cross_context__di_ratio` | 3.61 ✅ |
| `ma_geometry__slope_long_20` | 3.37 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.80 ✅ |
| `ma_cross_context__vol_rank_200` | 1.73 ✅ |
| `ma_cross_context__natr_14` | 1.55 ✅ |
| `ma_cross_context__adx_rank_200` | 1.36 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.25 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.25 ✅ |
| `ma_cross_context__adx_slope_5` | 1.25 ✅ |
| `ma_geometry__upper_wick` | 1.22 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.18 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.09 ✅ |
| `ma_geometry__n_cross_100` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03543, top_mi=0.0613, max_vif=7.41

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

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)
