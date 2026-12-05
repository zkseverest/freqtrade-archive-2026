# Feature Lab: t3_btc_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 10, 'long': 50, 'kind': 'sma'}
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
| 1 | `ma_cross_context__vol_x_adx` | 0.02004 | 0.0408 |
| 2 | `ma_geometry_ext__curv_long_10` | 0.01540 | 0.0452 |
| 3 | `ma_geometry__bar_range` | 0.01311 | 0.0040 |
| 4 | `ma_cross_context__vol_rank_200` | 0.00877 | 0.0110 |
| 5 | `ma_geometry__lower_wick` | 0.00803 | 0.0000 |
| 6 | `ma_geometry__dist` | 0.00753 | 0.0000 |
| 7 | `ma_cross_context__adx_rank_200` | 0.00572 | 0.0014 |
| 8 | `ma_cross_context__parkinson_20` | 0.00567 | 0.0261 |
| 9 | `ma_cross_context__atr_change_10` | 0.00501 | 0.0292 |
| 10 | `ma_cross_context__dist_high_w2` | 0.00438 | 0.0023 |
| 11 | `ma_cross_context__adx_change_1` | 0.00392 | 0.0214 |
| 12 | `ma_cross_context__adx_slope_5` | 0.00381 | 0.0195 |
| 13 | `ma_cross_context__bb_width_20` | 0.00329 | 0.0103 |
| 14 | `ma_cross_context__adx_14` | 0.00312 | 0.0219 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_x_adx` | 8.70 ⚠️ |
| `ma_cross_context__adx_rank_200` | 6.91 ⚠️ |
| `ma_cross_context__bb_width_20` | 6.00 ⚠️ |
| `ma_cross_context__parkinson_20` | 5.18 ⚠️ |
| `ma_cross_context__adx_14` | 4.04 ✅ |
| `ma_cross_context__vol_rank_200` | 3.74 ✅ |
| `ma_cross_context__adx_change_1` | 3.34 ✅ |
| `ma_cross_context__adx_slope_5` | 2.60 ✅ |
| `ma_geometry__bar_range` | 1.93 ✅ |
| `ma_cross_context__dist_high_w2` | 1.40 ✅ |
| `ma_geometry__dist` | 1.36 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.35 ✅ |
| `ma_geometry__lower_wick` | 1.33 ✅ |
| `ma_cross_context__atr_change_10` | 1.33 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02004, top_mi=0.0452, max_vif=8.70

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

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_ext_curv_long_10](plots/joint_ma_geometry_ext_curv_long_10.png)
