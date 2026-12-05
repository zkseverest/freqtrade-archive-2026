# Feature Lab: fn_TRX_sl14

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 1.5, 'mode': 'margin', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `TRX/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **99**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.00651 | 0.0441 |
| 2 | `ma_geometry__upper_wick` | 0.00631 | 0.0346 |
| 3 | `ma_geometry__slope_short_r2_10` | 0.00568 | 0.0006 |
| 4 | `ma_geometry__slope_long_3` | 0.00509 | 0.0416 |
| 5 | `ma_cross_context__vol_rank_200` | 0.00461 | 0.0085 |
| 6 | `ma_geometry__prev_state_len` | 0.00441 | 0.0083 |
| 7 | `ma_cross_context__bb_pos_20` | 0.00383 | 0.0308 |
| 8 | `ma_cross_context__dist_high_w1` | 0.00330 | 0.0304 |
| 9 | `ma_cross_context__gap_low_w1_m1` | 0.00300 | 0.0218 |
| 10 | `ma_cross_context__cusum_bars_since_s` | 0.00279 | 0.0133 |
| 11 | `ma_geometry_ext__slope_rank_short_100` | 0.00269 | 0.0340 |
| 12 | `ma_cross_context__vol_x_adx` | 0.00244 | 0.0150 |
| 13 | `ma_cross_context__bars_since_low_w1` | 0.00184 | 0.0030 |
| 14 | `ma_cross_context__adx_28` | 0.00145 | 0.0206 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_x_adx` | 2.85 ✅ |
| `ma_cross_context__bb_pos_20` | 2.58 ✅ |
| `ma_cross_context__vol_rank_200` | 2.47 ✅ |
| `ma_geometry_ext__slope_rank_short_100` | 2.03 ✅ |
| `ma_geometry__slope_long_3` | 1.89 ✅ |
| `ma_cross_context__dist_high_w1` | 1.65 ✅ |
| `ma_cross_context__adx_28` | 1.57 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.40 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.36 ✅ |
| `ma_cross_context__parkinson_20` | 1.25 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.17 ✅ |
| `ma_geometry__prev_state_len` | 1.15 ✅ |
| `ma_geometry__upper_wick` | 1.06 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00651, top_mi=0.0441, max_vif=2.85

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

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
