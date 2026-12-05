# Feature Lab: pp_bch_ch_pct36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.5, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'pct', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__rvol_ratio_10_50` | 0.00913 | 0.0359 |
| 2 | `ma_geometry__dist_pct` | 0.00738 | 0.0660 |
| 3 | `ma_cross_context__adx_slope_5` | 0.00565 | 0.0266 |
| 4 | `ma_cross_context__range_m1_over_w1` | 0.00494 | 0.0818 |
| 5 | `ma_cross_context__dist_high_w2` | 0.00464 | 0.0218 |
| 6 | `ma_geometry_ext__dist_reg_r2_10` | 0.00385 | 0.0099 |
| 7 | `ma_geometry__dist_pct_rank_200` | 0.00368 | 0.0141 |
| 8 | `ma_geometry__dist_z_50` | 0.00355 | 0.0326 |
| 9 | `ma_cross_context__expansion_age` | 0.00354 | 0.0117 |
| 10 | `ma_cross_context__atr_ratio_7_28` | 0.00344 | 0.0195 |
| 11 | `ma_cross_context__atr_change_10` | 0.00334 | 0.0161 |
| 12 | `ma_cross_context__bb_width_rank_200` | 0.00304 | 0.1126 |
| 13 | `ma_cross_context__cusum_net_s` | 0.00207 | 0.0193 |
| 14 | `ma_cross_context__bb_width_20` | 0.00155 | 0.2743 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__atr_ratio_7_28` | 3.60 ✅ |
| `ma_cross_context__atr_change_10` | 3.30 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.80 ✅ |
| `ma_cross_context__bb_width_20` | 2.66 ✅ |
| `ma_geometry__dist_z_50` | 2.44 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.37 ✅ |
| `ma_cross_context__dist_high_w2` | 2.00 ✅ |
| `ma_geometry__dist_pct` | 1.99 ✅ |
| `ma_cross_context__expansion_age` | 1.64 ✅ |
| `ma_cross_context__cusum_net_s` | 1.50 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.33 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.27 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.27 ✅ |
| `ma_cross_context__adx_slope_5` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00913, top_mi=0.2743, max_vif=3.60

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

![joint_ma_cross_context_adx_slope_5](plots/joint_ma_cross_context_adx_slope_5.png)

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)

![joint_ma_geometry_dist_pct](plots/joint_ma_geometry_dist_pct.png)
