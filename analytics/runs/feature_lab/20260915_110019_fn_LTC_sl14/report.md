# Feature Lab: fn_LTC_sl14

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'margin', 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `LTC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.01613 | 0.0310 |
| 2 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00899 | 0.0000 |
| 3 | `ma_cross_context__atr_change_10` | 0.00733 | 0.0116 |
| 4 | `ma_geometry__upper_wick` | 0.00699 | 0.0000 |
| 5 | `ma_geometry__lower_wick` | 0.00645 | 0.0551 |
| 6 | `ma_cross_context__cusum_flips_96` | 0.00551 | 0.0252 |
| 7 | `ma_geometry_ext__curv_short_5` | 0.00506 | 0.0349 |
| 8 | `ma_cross_context__cusum_bars_since_s` | 0.00479 | 0.0585 |
| 9 | `ma_cross_context__squeeze_age` | 0.00474 | 0.0222 |
| 10 | `ma_geometry__dist_lag5` | 0.00454 | 0.0221 |
| 11 | `ma_cross_context__pos_in_w2` | 0.00445 | 0.0167 |
| 12 | `ma_cross_context__vol_x_adx` | 0.00412 | 0.0327 |
| 13 | `ma_geometry__dist_std_20` | 0.00276 | 0.0000 |
| 14 | `ma_cross_context__adx_14` | 0.00208 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__curv_short_5` | 3.06 ✅ |
| `ma_geometry__dist_lag5` | 2.73 ✅ |
| `ma_cross_context__vol_x_adx` | 2.28 ✅ |
| `ma_cross_context__adx_14` | 2.24 ✅ |
| `ma_geometry__dist_std_20` | 1.55 ✅ |
| `ma_cross_context__atr_change_10` | 1.48 ✅ |
| `ma_cross_context__pos_in_w2` | 1.47 ✅ |
| `ma_cross_context__squeeze_age` | 1.31 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.30 ✅ |
| `ma_cross_context__parkinson_20` | 1.21 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.13 ✅ |
| `ma_geometry__lower_wick` | 1.10 ✅ |
| `ma_geometry__upper_wick` | 1.07 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01613, top_mi=0.0585, max_vif=3.06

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

![joint_ma_cross_context_atr_change_10](plots/joint_ma_cross_context_atr_change_10.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_ext_bars_since_px_cross_short](plots/joint_ma_geometry_ext_bars_since_px_cross_short.png)
