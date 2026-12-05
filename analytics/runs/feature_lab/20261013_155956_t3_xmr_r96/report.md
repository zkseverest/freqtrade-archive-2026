# Feature Lab: t3_xmr_r96

**Target:** `ma_cross_outcome` {'horizon': 96, 'sl_mult': 2.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `XMR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **95**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__slope_short_r2_10` | 0.01546 | 0.0070 |
| 2 | `ma_cross_context__adx_14` | 0.01057 | 0.0272 |
| 3 | `ma_geometry_ext__dist_reg_r2_10` | 0.00949 | 0.0056 |
| 4 | `ma_cross_context__di_minus` | 0.00931 | 0.0371 |
| 5 | `ma_cross_context__adx_28` | 0.00930 | 0.0408 |
| 6 | `ma_geometry__slope_long_r2_20` | 0.00826 | 0.0233 |
| 7 | `ma_cross_context__parkinson_20` | 0.00748 | 0.8430 |
| 8 | `ma_cross_context__bars_since_low_w1` | 0.00726 | 0.0200 |
| 9 | `ma_cross_context__gap_low_w1_m1` | 0.00673 | 0.0540 |
| 10 | `ma_cross_context__vol_rank_200` | 0.00606 | 0.1497 |
| 11 | `ma_geometry_ext__curv_short_5` | 0.00329 | 0.0368 |
| 12 | `ma_cross_context__cusum_fill_pos_f` | 0.00318 | 0.0276 |
| 13 | `ma_geometry__dist` | 0.00270 | 0.0208 |
| 14 | `ma_geometry__body` | 0.00250 | 0.0057 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__adx_14` | 3.32 ✅ |
| `ma_cross_context__adx_28` | 3.21 ✅ |
| `ma_geometry__dist` | 2.34 ✅ |
| `ma_geometry_ext__curv_short_5` | 1.81 ✅ |
| `ma_cross_context__di_minus` | 1.78 ✅ |
| `ma_cross_context__vol_rank_200` | 1.62 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.60 ✅ |
| `ma_geometry__body` | 1.53 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.50 ✅ |
| `ma_cross_context__parkinson_20` | 1.42 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.38 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.26 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.18 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.16 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01546, top_mi=0.8430, max_vif=3.32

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

![joint_ma_cross_context_adx_14](plots/joint_ma_cross_context_adx_14.png)

![joint_ma_geometry_ext_dist_reg_r2_10](plots/joint_ma_geometry_ext_dist_reg_r2_10.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
