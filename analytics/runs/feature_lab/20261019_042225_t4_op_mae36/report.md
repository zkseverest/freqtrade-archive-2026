# Feature Lab: t4_op_mae36

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `OP/USDT:USDT` | **TF:** `2h` | **Range:** `20230101-20260101`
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
| 1 | `ma_geometry__dist_std_20` | 0.01484 | 0.0536 |
| 2 | `ma_cross_context__vol_x_adx` | 0.01066 | 0.0144 |
| 3 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00930 | 0.1075 |
| 4 | `ma_cross_context__parkinson_20` | 0.00766 | 0.0688 |
| 5 | `ma_cross_context__adx_14` | 0.00741 | 0.0720 |
| 6 | `ma_cross_context__di_minus` | 0.00722 | 0.0494 |
| 7 | `ma_geometry__n_cross_50` | 0.00583 | 0.0300 |
| 8 | `ma_cross_context__gap_low_w1_m1` | 0.00572 | 0.1036 |
| 9 | `ma_cross_context__adx_fast_slow` | 0.00365 | 0.0844 |
| 10 | `ma_geometry_ext__curv_long_10` | 0.00342 | 0.0131 |
| 11 | `ma_geometry__n_cross_100` | 0.00320 | 0.0776 |
| 12 | `ma_geometry__dist_lag1` | 0.00300 | 0.0000 |
| 13 | `ma_cross_context__pos_in_w2` | 0.00284 | 0.0234 |
| 14 | `ma_cross_context__cusum_flips_96` | 0.00241 | 0.0121 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__n_cross_100` | 2.88 ✅ |
| `ma_cross_context__adx_14` | 2.79 ✅ |
| `ma_geometry__n_cross_50` | 2.67 ✅ |
| `ma_cross_context__vol_x_adx` | 2.65 ✅ |
| `ma_cross_context__di_minus` | 2.26 ✅ |
| `ma_geometry__dist_lag1` | 2.04 ✅ |
| `ma_cross_context__pos_in_w2` | 1.79 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.70 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.40 ✅ |
| `ma_cross_context__parkinson_20` | 1.38 ✅ |
| `ma_geometry__dist_std_20` | 1.34 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.34 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.28 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.21 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01484, top_mi=0.1075, max_vif=2.88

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

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)

![joint_ma_geometry_ext_bars_since_px_cross_short](plots/joint_ma_geometry_ext_bars_since_px_cross_short.png)
