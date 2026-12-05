# Feature Lab: t3_1inch_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 8, 'long': 34, 'kind': 'ema'}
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
| 1 | `ma_cross_context__vol_x_adx` | 0.01493 | 0.0257 |
| 2 | `ma_cross_context__pos_in_m1` | 0.01275 | 0.0046 |
| 3 | `ma_geometry_ext__curv_long_10` | 0.00872 | 0.0109 |
| 4 | `ma_cross_context__bars_since_low_w1` | 0.00764 | 0.0155 |
| 5 | `ma_cross_context__vol_rank_200` | 0.00578 | 0.0060 |
| 6 | `ma_cross_context__rvol_ratio_10_50` | 0.00520 | 0.0184 |
| 7 | `ma_cross_context__adx_rank_200` | 0.00520 | 0.0191 |
| 8 | `ma_geometry__dist_pct` | 0.00518 | 0.0000 |
| 9 | `ma_geometry__n_cross_100` | 0.00505 | 0.0000 |
| 10 | `ma_cross_context__bb_width_rank_200` | 0.00456 | 0.0032 |
| 11 | `ma_geometry_ext__atr_vs_dist` | 0.00402 | 0.0049 |
| 12 | `ma_geometry__efficiency_20` | 0.00329 | 0.0027 |
| 13 | `ma_geometry__dist_pct_rank_200` | 0.00239 | 0.0000 |
| 14 | `ma_geometry__close_pos_in_bar` | 0.00235 | 0.0144 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_x_adx` | 6.37 ⚠️ |
| `ma_cross_context__vol_rank_200` | 4.10 ✅ |
| `ma_cross_context__adx_rank_200` | 3.76 ✅ |
| `ma_geometry__dist_pct_rank_200` | 2.63 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.36 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 2.33 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.74 ✅ |
| `ma_geometry__dist_pct` | 1.62 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.42 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.41 ✅ |
| `ma_cross_context__pos_in_m1` | 1.38 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.35 ✅ |
| `ma_geometry__n_cross_100` | 1.13 ✅ |
| `ma_geometry__efficiency_20` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01493, top_mi=0.0257, max_vif=6.37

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

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_ext_curv_long_10](plots/joint_ma_geometry_ext_curv_long_10.png)
