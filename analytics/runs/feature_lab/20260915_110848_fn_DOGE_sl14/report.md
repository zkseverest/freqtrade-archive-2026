# Feature Lab: fn_DOGE_sl14

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.0, 'mode': 'margin', 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `DOGE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_rank_200` | 0.02460 | 0.0080 |
| 2 | `ma_cross_context__parkinson_20` | 0.02387 | 0.0348 |
| 3 | `ma_cross_context__vol_x_adx` | 0.01572 | 0.0386 |
| 4 | `ma_geometry__dist_min_20` | 0.00719 | 0.0000 |
| 5 | `ma_geometry__slope_short_r2_10` | 0.00671 | 0.0344 |
| 6 | `ma_cross_context__bb_width_20` | 0.00459 | 0.0335 |
| 7 | `ma_cross_context__squeeze_age` | 0.00446 | 0.0531 |
| 8 | `ma_cross_context__cusum_bars_since_s` | 0.00415 | 0.0155 |
| 9 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00387 | 0.0114 |
| 10 | `ma_cross_context__atr_ratio_7_28` | 0.00317 | 0.0018 |
| 11 | `ma_geometry_ext__mid_vs_long` | 0.00297 | 0.0520 |
| 12 | `ma_cross_context__bars_since_high_w1` | 0.00280 | 0.0325 |
| 13 | `ma_cross_context__adx_change_1` | 0.00245 | 0.0098 |
| 14 | `ma_geometry__prev_state_len` | 0.00242 | 0.0318 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 6.55 ⚠️ |
| `ma_cross_context__parkinson_20` | 5.99 ⚠️ |
| `ma_cross_context__vol_rank_200` | 3.22 ✅ |
| `ma_cross_context__vol_x_adx` | 2.72 ✅ |
| `ma_geometry__dist_min_20` | 2.69 ✅ |
| `ma_geometry_ext__mid_vs_long` | 2.36 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.85 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.57 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.51 ✅ |
| `ma_cross_context__squeeze_age` | 1.44 ✅ |
| `ma_cross_context__adx_change_1` | 1.37 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.30 ✅ |
| `ma_geometry__prev_state_len` | 1.28 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.15 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02460, top_mi=0.0531, max_vif=6.55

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)
