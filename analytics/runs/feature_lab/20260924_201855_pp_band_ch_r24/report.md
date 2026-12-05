# Feature Lab: pp_band_ch_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_cross_context__dist_low_w2` | 0.00975 | 0.0205 |
| 2 | `ma_geometry__slope_short_10` | 0.00903 | 0.0171 |
| 3 | `ma_cross_context__bb_width_20` | 0.00719 | 0.2346 |
| 4 | `ma_geometry__bar_range` | 0.00538 | 0.0105 |
| 5 | `ma_cross_context__natr_14` | 0.00393 | 0.6258 |
| 6 | `ma_geometry__dist_max_20` | 0.00376 | 0.0290 |
| 7 | `ma_cross_context__adx_change_1` | 0.00356 | 0.0143 |
| 8 | `ma_cross_context__bb_width_rank_200` | 0.00324 | 0.0831 |
| 9 | `ma_geometry__bar_above_long` | 0.00317 | 0.0114 |
| 10 | `ma_cross_context__dist_low_m1` | 0.00290 | 0.0348 |
| 11 | `ma_cross_context__parkinson_20` | 0.00273 | 0.4747 |
| 12 | `ma_geometry_ext__px_vs_xlong` | 0.00236 | 0.0221 |
| 13 | `ma_geometry__lower_wick` | 0.00228 | 0.0189 |
| 14 | `ma_geometry_ext__px_above_short_frac_20` | 0.00135 | 0.0079 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__natr_14` | 7.50 ⚠️ |
| `ma_cross_context__bb_width_20` | 6.28 ⚠️ |
| `ma_cross_context__parkinson_20` | 5.64 ⚠️ |
| `ma_geometry_ext__px_vs_xlong` | 2.95 ✅ |
| `ma_cross_context__dist_low_w2` | 2.55 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.46 ✅ |
| `ma_geometry__dist_max_20` | 2.28 ✅ |
| `ma_geometry__bar_above_long` | 2.18 ✅ |
| `ma_cross_context__dist_low_m1` | 2.14 ✅ |
| `ma_geometry__bar_range` | 1.38 ✅ |
| `ma_geometry__slope_short_10` | 1.38 ✅ |
| `ma_geometry__lower_wick` | 1.30 ✅ |
| `ma_cross_context__adx_change_1` | 1.21 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.21 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00975, top_mi=0.6258, max_vif=7.50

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_geometry_slope_short_10](plots/joint_ma_geometry_slope_short_10.png)
