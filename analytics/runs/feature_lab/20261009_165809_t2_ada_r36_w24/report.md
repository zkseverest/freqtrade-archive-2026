# Feature Lab: t2_ada_r36_w24

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.5, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 12, 'long': 48, 'kind': 'ema'}
**Pair:** `ADA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **89**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__body_to_range` | 0.02730 | 0.0424 |
| 2 | `ma_geometry__lower_wick` | 0.02620 | 0.0000 |
| 3 | `ma_cross_context__pos_in_w2` | 0.02529 | 0.1018 |
| 4 | `ma_cross_context__adx_change_1` | 0.00868 | 0.0190 |
| 5 | `ma_cross_context__cusum_flips_96` | 0.00832 | 0.0117 |
| 6 | `ma_geometry__slope_long_r2_20` | 0.00759 | 0.0912 |
| 7 | `ma_geometry_ext__px_above_short_frac_20` | 0.00682 | 0.0532 |
| 8 | `ma_cross_context__parkinson_20` | 0.00574 | 0.1048 |
| 9 | `ma_cross_context__cusum_fill_neg_s` | 0.00567 | 0.0324 |
| 10 | `ma_geometry__dist_pct_rank_200` | 0.00471 | 0.0018 |
| 11 | `ma_geometry_ext__dist_curv_10` | 0.00374 | 0.0282 |
| 12 | `ma_geometry__dist_max_20` | 0.00331 | 0.0000 |
| 13 | `ma_cross_context__cusum_rate_96` | 0.00314 | 0.1140 |
| 14 | `ma_cross_context__dist_high_w1` | 0.00282 | 0.0022 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_high_w1` | 3.10 ✅ |
| `ma_geometry_ext__dist_curv_10` | 2.89 ✅ |
| `ma_cross_context__cusum_rate_96` | 2.45 ✅ |
| `ma_geometry__dist_max_20` | 2.45 ✅ |
| `ma_cross_context__pos_in_w2` | 2.12 ✅ |
| `ma_cross_context__cusum_flips_96` | 2.08 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.84 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.56 ✅ |
| `ma_geometry__lower_wick` | 1.50 ✅ |
| `ma_geometry__body_to_range` | 1.34 ✅ |
| `ma_cross_context__adx_change_1` | 1.33 ✅ |
| `ma_cross_context__parkinson_20` | 1.28 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.27 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02730, top_mi=0.1140, max_vif=3.10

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

![joint_ma_cross_context_pos_in_w2](plots/joint_ma_cross_context_pos_in_w2.png)

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
