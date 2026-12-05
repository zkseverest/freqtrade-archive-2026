# Feature Lab: pp_hbar_fa_pct36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'pct', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_rank_200` | 0.02234 | 0.2128 |
| 2 | `ma_cross_context__adx_28` | 0.00757 | 0.0544 |
| 3 | `ma_geometry_ext__xlong_slope_20` | 0.00707 | 0.0082 |
| 4 | `ma_geometry__bar_range` | 0.00604 | 0.0185 |
| 5 | `ma_cross_context__adx_change_1` | 0.00569 | 0.0070 |
| 6 | `ma_geometry_ext__dist_reg_r2_10` | 0.00507 | 0.0108 |
| 7 | `ma_geometry__px_vs_long_pct` | 0.00405 | 0.0765 |
| 8 | `ma_cross_context__range_w1` | 0.00271 | 0.0091 |
| 9 | `ma_cross_context__cusum_bars_since_s` | 0.00240 | 0.0571 |
| 10 | `ma_cross_context__cusum_net_s` | 0.00219 | 0.0502 |
| 11 | `ma_cross_context__atr_ratio_7_28` | 0.00205 | 0.0616 |
| 12 | `ma_cross_context__di_ratio` | 0.00200 | 0.0183 |
| 13 | `ma_cross_context__cusum_fill_neg_f` | 0.00196 | 0.0121 |
| 14 | `ma_cross_context__pos_in_m1` | 0.00177 | 0.0535 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__xlong_slope_20` | 2.52 ✅ |
| `ma_cross_context__di_ratio` | 2.34 ✅ |
| `ma_geometry__px_vs_long_pct` | 2.21 ✅ |
| `ma_cross_context__vol_rank_200` | 1.86 ✅ |
| `ma_cross_context__cusum_net_s` | 1.75 ✅ |
| `ma_cross_context__pos_in_m1` | 1.72 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.66 ✅ |
| `ma_cross_context__adx_28` | 1.66 ✅ |
| `ma_geometry__bar_range` | 1.51 ✅ |
| `ma_cross_context__range_w1` | 1.42 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.39 ✅ |
| `ma_cross_context__adx_change_1` | 1.36 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.23 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02234, top_mi=0.2128, max_vif=2.52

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

![joint_ma_cross_context_adx_28](plots/joint_ma_cross_context_adx_28.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_ext_xlong_slope_20](plots/joint_ma_geometry_ext_xlong_slope_20.png)
