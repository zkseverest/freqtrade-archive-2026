# Feature Lab: pp_bch_fa_pct36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'pct', 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__rvol_ratio_10_50` | 0.00801 | 0.0303 |
| 2 | `ma_cross_context__bb_width_rank_200` | 0.00662 | 0.1137 |
| 3 | `ma_cross_context__range_w1` | 0.00647 | 0.0341 |
| 4 | `ma_cross_context__bars_since_high_w1` | 0.00578 | 0.0137 |
| 5 | `ma_cross_context__cusum_bars_since_s` | 0.00541 | 0.0376 |
| 6 | `ma_geometry_ext__dist_reg_slope_10` | 0.00525 | 0.0334 |
| 7 | `ma_cross_context__cusum_net_s` | 0.00500 | 0.0205 |
| 8 | `ma_cross_context__adx_change_1` | 0.00424 | 0.0265 |
| 9 | `ma_cross_context__parkinson_20` | 0.00417 | 0.8749 |
| 10 | `ma_geometry_ext__px_vs_mid` | 0.00397 | 0.0119 |
| 11 | `ma_cross_context__pos_in_w1` | 0.00394 | 0.0181 |
| 12 | `ma_geometry__bar_range` | 0.00376 | 0.0243 |
| 13 | `ma_geometry__dist_z_50` | 0.00356 | 0.0340 |
| 14 | `ma_cross_context__range_m1_over_w1` | 0.00350 | 0.1048 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 4.06 ✅ |
| `ma_cross_context__pos_in_w1` | 3.13 ✅ |
| `ma_geometry__dist_z_50` | 2.46 ✅ |
| `ma_cross_context__bars_since_high_w1` | 2.18 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.08 ✅ |
| `ma_geometry_ext__dist_reg_slope_10` | 2.07 ✅ |
| `ma_cross_context__range_w1` | 2.00 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.86 ✅ |
| `ma_cross_context__cusum_net_s` | 1.84 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.79 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.67 ✅ |
| `ma_cross_context__parkinson_20` | 1.49 ✅ |
| `ma_geometry__bar_range` | 1.42 ✅ |
| `ma_cross_context__adx_change_1` | 1.26 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00801, top_mi=0.8749, max_vif=4.06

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

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_cross_context_range_w1](plots/joint_ma_cross_context_range_w1.png)

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)
