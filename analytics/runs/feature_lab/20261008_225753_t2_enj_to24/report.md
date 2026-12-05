# Feature Lab: t2_enj_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `ENJ/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bars_since_high_w1` | 0.00610 | 0.0270 |
| 2 | `ma_cross_context__rvol_ratio_10_50` | 0.00498 | 0.0165 |
| 3 | `ma_geometry__dist_pct_rank_200` | 0.00452 | 0.0000 |
| 4 | `ma_cross_context__cusum_flips_96` | 0.00434 | 0.0573 |
| 5 | `ma_geometry__body_to_range` | 0.00377 | 0.0026 |
| 6 | `ma_geometry__slope_long_3` | 0.00366 | 0.0000 |
| 7 | `ma_geometry_ext__ribbon_width` | 0.00346 | 0.0083 |
| 8 | `ma_cross_context__cusum_net_f` | 0.00346 | 0.0204 |
| 9 | `ma_cross_context__parkinson_20` | 0.00322 | 0.0221 |
| 10 | `ma_cross_context__gap_low_w1_m1` | 0.00209 | 0.0510 |
| 11 | `ma_cross_context__pos_in_w2` | 0.00182 | 0.0083 |
| 12 | `ma_geometry__slope_agree` | 0.00116 | 0.0479 |
| 13 | `ma_cross_context__di_agree_dir` | 0.00084 | 0.0171 |
| 14 | `ma_geometry_ext__ribbon_order` | 0.00054 | 0.0646 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w2` | 1.73 ✅ |
| `ma_geometry_ext__ribbon_order` | 1.67 ✅ |
| `ma_geometry__slope_long_3` | 1.60 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.45 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.40 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.32 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.26 ✅ |
| `ma_cross_context__parkinson_20` | 1.21 ✅ |
| `ma_cross_context__cusum_net_f` | 1.13 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.10 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.09 ✅ |
| `ma_geometry__slope_agree` | 1.09 ✅ |
| `ma_geometry__body_to_range` | 1.06 ✅ |
| `ma_cross_context__di_agree_dir` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00610, top_mi=0.0646, max_vif=1.73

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

![joint_ma_cross_context_bars_since_high_w1](plots/joint_ma_cross_context_bars_since_high_w1.png)

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)

![joint_ma_geometry_dist_pct_rank_200](plots/joint_ma_geometry_dist_pct_rank_200.png)
