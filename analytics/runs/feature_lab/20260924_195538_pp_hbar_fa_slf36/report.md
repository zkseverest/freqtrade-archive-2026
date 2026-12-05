# Feature Lab: pp_hbar_fa_slf36

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 1.5, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__vol_rank_200` | 0.01360 | 0.0126 |
| 2 | `ma_cross_context__cusum_fill_pos_s` | 0.01017 | 0.0103 |
| 3 | `ma_geometry__bar_range` | 0.00675 | 0.0000 |
| 4 | `ma_cross_context__atr_ratio_7_28` | 0.00597 | 0.0104 |
| 5 | `ma_geometry_ext__dist_reg_r2_10` | 0.00430 | 0.0022 |
| 6 | `ma_cross_context__parkinson_20` | 0.00355 | 0.0250 |
| 7 | `ma_geometry__dist_pct_rank_200` | 0.00161 | 0.0000 |
| 8 | `ma_cross_context__range_w1` | 0.00158 | 0.0028 |
| 9 | `ma_geometry__n_cross_100` | 0.00151 | 0.0060 |
| 10 | `ma_geometry__dist_lag5` | 0.00139 | 0.0000 |
| 11 | `ma_cross_context__bb_pos_20` | 0.00119 | 0.0034 |
| 12 | `ma_geometry__slope_short_streak` | 0.00112 | 0.0274 |
| 13 | `ma_cross_context__adx_28` | 0.00111 | 0.0114 |
| 14 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00106 | 0.0032 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag5` | 2.36 ✅ |
| `ma_geometry__slope_short_streak` | 2.10 ✅ |
| `ma_cross_context__vol_rank_200` | 1.97 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.84 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.63 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.62 ✅ |
| `ma_geometry__bar_range` | 1.60 ✅ |
| `ma_cross_context__bb_pos_20` | 1.55 ✅ |
| `ma_cross_context__adx_28` | 1.53 ✅ |
| `ma_cross_context__parkinson_20` | 1.50 ✅ |
| `ma_cross_context__range_w1` | 1.38 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.26 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.09 ✅ |
| `ma_geometry__n_cross_100` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01360, top_mi=0.0274, max_vif=2.36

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

![joint_ma_cross_context_cusum_fill_pos_s](plots/joint_ma_cross_context_cusum_fill_pos_s.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)
