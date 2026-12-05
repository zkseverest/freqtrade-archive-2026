# Feature Lab: pp_near_ch_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bars_since_high_w1` | 0.02097 | 0.0008 |
| 2 | `ma_geometry__dist_pct_rank_200` | 0.01380 | 0.0119 |
| 3 | `ma_cross_context__adx_fast_slow` | 0.00948 | 0.0393 |
| 4 | `ma_cross_context__dist_low_w2` | 0.00933 | 0.0541 |
| 5 | `ma_geometry__slope_short_r2_10` | 0.00892 | 0.0000 |
| 6 | `ma_cross_context__vol_x_adx` | 0.00640 | 0.0075 |
| 7 | `ma_cross_context__gap_low_w1_m1` | 0.00528 | 0.0118 |
| 8 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00466 | 0.0550 |
| 9 | `ma_cross_context__atr_ratio_7_28` | 0.00462 | 0.0337 |
| 10 | `ma_geometry__dist_lag5` | 0.00446 | 0.0000 |
| 11 | `ma_cross_context__rvol_ratio_10_50` | 0.00442 | 0.0282 |
| 12 | `ma_cross_context__cusum_align_f_s` | 0.00400 | 0.0362 |
| 13 | `ma_cross_context__adx_14` | 0.00325 | 0.0085 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__rvol_ratio_10_50` | 2.55 ✅ |
| `ma_cross_context__vol_x_adx` | 2.50 ✅ |
| `ma_cross_context__adx_14` | 2.34 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 2.05 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.64 ✅ |
| `ma_geometry__dist_lag5` | 1.61 ✅ |
| `ma_cross_context__dist_low_w2` | 1.43 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.36 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.25 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.24 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.20 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.15 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.02097, top_mi=0.0550, max_vif=2.55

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

![joint_ma_cross_context_bars_since_high_w1](plots/joint_ma_cross_context_bars_since_high_w1.png)

![joint_ma_geometry_dist_pct_rank_200](plots/joint_ma_geometry_dist_pct_rank_200.png)
