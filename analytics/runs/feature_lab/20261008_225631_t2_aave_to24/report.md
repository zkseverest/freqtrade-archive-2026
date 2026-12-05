# Feature Lab: t2_aave_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `AAVE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **92**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__approach_gap` | 0.01231 | 0.0119 |
| 2 | `ma_geometry__efficiency_20` | 0.00997 | 0.0152 |
| 3 | `ma_geometry__slope_short_r2_10` | 0.00948 | 0.0160 |
| 4 | `ma_cross_context__vol_rank_200` | 0.00773 | 0.0035 |
| 5 | `ma_cross_context__adx_fast_slow` | 0.00767 | 0.0100 |
| 6 | `ma_cross_context__cusum_flips_96` | 0.00706 | 0.0415 |
| 7 | `ma_geometry_ext__px_above_short_frac_20` | 0.00694 | 0.0285 |
| 8 | `ma_cross_context__di_plus` | 0.00635 | 0.0170 |
| 9 | `ma_cross_context__cusum_net_s` | 0.00578 | 0.0299 |
| 10 | `ma_cross_context__rvol_ratio_10_50` | 0.00512 | 0.0107 |
| 11 | `ma_geometry_ext__ribbon_width` | 0.00487 | 0.0141 |
| 12 | `ma_cross_context__parkinson_20` | 0.00432 | 0.0340 |
| 13 | `ma_cross_context__cusum_fill_neg_s` | 0.00423 | 0.0229 |
| 14 | `ma_cross_context__atr_ratio_7_28` | 0.00306 | 0.0272 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_fill_neg_s` | 4.56 ✅ |
| `ma_cross_context__cusum_net_s` | 4.53 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.54 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 2.31 ✅ |
| `ma_cross_context__vol_rank_200` | 1.99 ✅ |
| `ma_cross_context__parkinson_20` | 1.55 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.53 ✅ |
| `ma_cross_context__di_plus` | 1.50 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.42 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.27 ✅ |
| `ma_geometry__approach_gap` | 1.24 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.18 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.15 ✅ |
| `ma_geometry__efficiency_20` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01231, top_mi=0.0415, max_vif=4.56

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

![joint_ma_geometry_approach_gap](plots/joint_ma_geometry_approach_gap.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
