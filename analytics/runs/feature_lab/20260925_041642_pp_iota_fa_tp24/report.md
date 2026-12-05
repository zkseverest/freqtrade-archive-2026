# Feature Lab: pp_iota_fa_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.01755 | 0.0187 |
| 2 | `ma_geometry__body_to_range` | 0.01601 | 0.0210 |
| 3 | `ma_cross_context__cusum_rate_96` | 0.01114 | 0.0136 |
| 4 | `ma_cross_context__squeeze_age` | 0.01010 | 0.0466 |
| 5 | `ma_geometry__lower_wick` | 0.00861 | 0.0000 |
| 6 | `ma_cross_context__vol_rank_200` | 0.00730 | 0.0049 |
| 7 | `ma_geometry__efficiency_20` | 0.00579 | 0.0000 |
| 8 | `ma_cross_context__pos_in_w1` | 0.00534 | 0.0018 |
| 9 | `ma_geometry__slope_long_20` | 0.00529 | 0.0049 |
| 10 | `ma_geometry__dist_z_50` | 0.00490 | 0.0071 |
| 11 | `ma_cross_context__rvol_ratio_10_50` | 0.00465 | 0.0081 |
| 12 | `ma_geometry__bar_above_long` | 0.00363 | 0.0042 |
| 13 | `ma_geometry__approach_gap` | 0.00362 | 0.0032 |
| 14 | `ma_cross_context__bb_width_20` | 0.00356 | 0.0172 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__parkinson_20` | 3.26 ✅ |
| `ma_cross_context__bb_width_20` | 3.22 ✅ |
| `ma_geometry__slope_long_20` | 2.99 ✅ |
| `ma_cross_context__pos_in_w1` | 2.58 ✅ |
| `ma_cross_context__vol_rank_200` | 2.34 ✅ |
| `ma_geometry__bar_above_long` | 2.10 ✅ |
| `ma_geometry__dist_z_50` | 1.98 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.46 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.35 ✅ |
| `ma_cross_context__squeeze_age` | 1.35 ✅ |
| `ma_geometry__lower_wick` | 1.25 ✅ |
| `ma_geometry__body_to_range` | 1.22 ✅ |
| `ma_geometry__approach_gap` | 1.08 ✅ |
| `ma_geometry__efficiency_20` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01755, top_mi=0.0466, max_vif=3.26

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

![joint_ma_cross_context_cusum_rate_96](plots/joint_ma_cross_context_cusum_rate_96.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)
