# Feature Lab: t3_btc_mae24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `BTC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__vol_x_adx` | 0.04077 | 0.0218 |
| 2 | `ma_cross_context__parkinson_20` | 0.02627 | 0.0295 |
| 3 | `ma_geometry_ext__curv_long_10` | 0.02068 | 0.0393 |
| 4 | `ma_cross_context__adx_slope_5` | 0.01952 | 0.0114 |
| 5 | `ma_cross_context__adx_14` | 0.00755 | 0.0078 |
| 6 | `ma_geometry_ext__dist_reg_r2_10` | 0.00717 | 0.0246 |
| 7 | `ma_cross_context__adx_rank_200` | 0.00675 | 0.0173 |
| 8 | `ma_cross_context__dist_low_w2` | 0.00650 | 0.0326 |
| 9 | `ma_cross_context__atr_change_10` | 0.00635 | 0.0405 |
| 10 | `ma_geometry_ext__px_vs_xlong` | 0.00505 | 0.0777 |
| 11 | `ma_cross_context__cusum_bars_since_s` | 0.00479 | 0.0248 |
| 12 | `ma_cross_context__cusum_rate_96` | 0.00435 | 0.0099 |
| 13 | `ma_geometry__dist_z_50` | 0.00406 | 0.0000 |
| 14 | `ma_cross_context__vol_rank_200` | 0.00374 | 0.0444 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_x_adx` | 8.54 ⚠️ |
| `ma_cross_context__adx_rank_200` | 7.02 ⚠️ |
| `ma_cross_context__vol_rank_200` | 4.29 ✅ |
| `ma_cross_context__adx_14` | 3.74 ✅ |
| `ma_cross_context__dist_low_w2` | 2.36 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 2.18 ✅ |
| `ma_geometry__dist_z_50` | 1.85 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.73 ✅ |
| `ma_cross_context__parkinson_20` | 1.67 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.42 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.35 ✅ |
| `ma_cross_context__atr_change_10` | 1.28 ✅ |
| `ma_cross_context__adx_slope_5` | 1.17 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04077, top_mi=0.0777, max_vif=8.54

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

![joint_ma_geometry_ext_curv_long_10](plots/joint_ma_geometry_ext_curv_long_10.png)
