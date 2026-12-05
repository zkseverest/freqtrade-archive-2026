# Feature Lab: t3_trx_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `TRX/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **97**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry_ext__dist_curv_10` | 0.00742 | 0.0130 |
| 2 | `ma_geometry_ext__ribbon_width` | 0.00702 | 0.0167 |
| 3 | `ma_cross_context__adx_rank_200` | 0.00579 | 0.0121 |
| 4 | `ma_cross_context__atr_ratio_7_28` | 0.00569 | 0.0493 |
| 5 | `ma_geometry__slope_long_20` | 0.00564 | 0.0102 |
| 6 | `ma_cross_context__vol_rank_200` | 0.00404 | 0.1845 |
| 7 | `ma_cross_context__pos_in_m1` | 0.00262 | 0.0517 |
| 8 | `ma_geometry__approach_gap` | 0.00231 | 0.0495 |
| 9 | `ma_cross_context__range_m1_over_w1` | 0.00178 | 0.1029 |
| 10 | `ma_geometry__lower_wick` | 0.00138 | 0.0158 |
| 11 | `ma_cross_context__dist_high_m1` | 0.00099 | 0.0502 |
| 12 | `ma_cross_context__adx_14` | 0.00062 | 0.0293 |
| 13 | `ma_cross_context__cusum_rate_96` | 0.00056 | 0.0561 |
| 14 | `ma_cross_context__cusum_fill_pos_s` | 0.00020 | 0.0216 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_high_m1` | 5.79 ⚠️ |
| `ma_cross_context__adx_14` | 4.80 ✅ |
| `ma_cross_context__pos_in_m1` | 4.57 ✅ |
| `ma_cross_context__adx_rank_200` | 3.77 ✅ |
| `ma_cross_context__range_m1_over_w1` | 2.53 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.13 ✅ |
| `ma_cross_context__vol_rank_200` | 1.78 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.47 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.45 ✅ |
| `ma_geometry_ext__dist_curv_10` | 1.42 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.37 ✅ |
| `ma_geometry__slope_long_20` | 1.37 ✅ |
| `ma_geometry__approach_gap` | 1.09 ✅ |
| `ma_geometry__lower_wick` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00742, top_mi=0.1845, max_vif=5.79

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

![joint_ma_cross_context_adx_rank_200](plots/joint_ma_cross_context_adx_rank_200.png)

![joint_ma_geometry_ext_dist_curv_10](plots/joint_ma_geometry_ext_dist_curv_10.png)

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)
