# Feature Lab: fn_1INCH_sl14

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'margin', 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `1INCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.03408 | 0.0402 |
| 2 | `ma_cross_context__vol_x_adx` | 0.02341 | 0.0390 |
| 3 | `ma_geometry__slope_long_10` | 0.01725 | 0.0055 |
| 4 | `ma_cross_context__di_plus` | 0.01214 | 0.0399 |
| 5 | `ma_cross_context__rvol_ratio_10_50` | 0.00986 | 0.0000 |
| 6 | `ma_geometry_ext__px_vs_xlong` | 0.00974 | 0.0177 |
| 7 | `ma_geometry__upper_wick` | 0.00764 | 0.0000 |
| 8 | `ma_geometry_ext__short_vs_mid` | 0.00733 | 0.0512 |
| 9 | `ma_geometry__dist_pct` | 0.00684 | 0.0322 |
| 10 | `ma_geometry__body` | 0.00610 | 0.0000 |
| 11 | `ma_cross_context__cusum_align_f_s` | 0.00540 | 0.0112 |
| 12 | `ma_cross_context__gap_low_w1_m1` | 0.00512 | 0.0110 |
| 13 | `ma_cross_context__cusum_fill_neg_f` | 0.00485 | 0.0258 |
| 14 | `ma_geometry__dist_pct_rank_200` | 0.00468 | 0.0130 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 4.63 ✅ |
| `ma_geometry__dist_pct` | 4.28 ✅ |
| `ma_geometry_ext__short_vs_mid` | 3.86 ✅ |
| `ma_geometry__body` | 2.98 ✅ |
| `ma_cross_context__di_plus` | 2.68 ✅ |
| `ma_geometry__slope_long_10` | 2.31 ✅ |
| `ma_cross_context__vol_x_adx` | 1.44 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.38 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.35 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.33 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.28 ✅ |
| `ma_cross_context__parkinson_20` | 1.25 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.14 ✅ |
| `ma_geometry__upper_wick` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03408, top_mi=0.0512, max_vif=4.63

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

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_slope_long_10](plots/joint_ma_geometry_slope_long_10.png)
