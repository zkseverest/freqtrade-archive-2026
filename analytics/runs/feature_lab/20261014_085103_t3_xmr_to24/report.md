# Feature Lab: t3_xmr_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.00802 | 0.0070 |
| 2 | `ma_geometry_ext__dist_reg_slope_10` | 0.00764 | 0.0248 |
| 3 | `ma_cross_context__pos_in_m1` | 0.00628 | 0.0041 |
| 4 | `ma_cross_context__adx_change_1` | 0.00603 | 0.0015 |
| 5 | `ma_cross_context__bb_width_20` | 0.00588 | 0.0406 |
| 6 | `ma_cross_context__vol_x_adx` | 0.00468 | 0.0294 |
| 7 | `ma_cross_context__adx_28` | 0.00428 | 0.0111 |
| 8 | `ma_cross_context__pos_in_w2` | 0.00419 | 0.0297 |
| 9 | `ma_cross_context__atr_change_10` | 0.00416 | 0.0307 |
| 10 | `ma_geometry__dist_std_20` | 0.00374 | 0.0002 |
| 11 | `ma_cross_context__cusum_bars_since_f` | 0.00355 | 0.0250 |
| 12 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00304 | 0.0097 |
| 13 | `ma_cross_context__squeeze_age` | 0.00251 | 0.0301 |
| 14 | `ma_cross_context__dist_high_w2` | 0.00207 | 0.0005 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_high_w2` | 4.08 ✅ |
| `ma_cross_context__pos_in_w2` | 3.94 ✅ |
| `ma_cross_context__vol_x_adx` | 3.07 ✅ |
| `ma_cross_context__vol_rank_200` | 2.80 ✅ |
| `ma_cross_context__pos_in_m1` | 2.56 ✅ |
| `ma_cross_context__adx_28` | 2.55 ✅ |
| `ma_cross_context__bb_width_20` | 1.63 ✅ |
| `ma_geometry__dist_std_20` | 1.59 ✅ |
| `ma_cross_context__squeeze_age` | 1.51 ✅ |
| `ma_cross_context__atr_change_10` | 1.50 ✅ |
| `ma_cross_context__adx_change_1` | 1.30 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.18 ✅ |
| `ma_geometry_ext__dist_reg_slope_10` | 1.12 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00802, top_mi=0.0406, max_vif=4.08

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

![joint_ma_cross_context_pos_in_m1](plots/joint_ma_cross_context_pos_in_m1.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_ext_dist_reg_slope_10](plots/joint_ma_geometry_ext_dist_reg_slope_10.png)
