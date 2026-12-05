# Feature Lab: t2_egld_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `EGLD/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.03694 | 0.0149 |
| 2 | `ma_geometry__slope_long_3` | 0.01112 | 0.0024 |
| 3 | `ma_cross_context__bb_width_20` | 0.00986 | 0.0125 |
| 4 | `ma_geometry__bar_range` | 0.00973 | 0.0328 |
| 5 | `ma_cross_context__adx_14` | 0.00888 | 0.0101 |
| 6 | `ma_cross_context__adx_change_1` | 0.00734 | 0.0164 |
| 7 | `ma_cross_context__gap_low_w1_m1` | 0.00706 | 0.0141 |
| 8 | `ma_cross_context__adx_fast_slow` | 0.00634 | 0.0410 |
| 9 | `ma_cross_context__cusum_bars_since_s` | 0.00531 | 0.0093 |
| 10 | `ma_cross_context__cusum_net_f` | 0.00339 | 0.0376 |
| 11 | `ma_geometry__dist_pct_rank_200` | 0.00294 | 0.0455 |
| 12 | `ma_cross_context__cusum_fill_pos_f` | 0.00269 | 0.0472 |
| 13 | `ma_geometry__upper_wick` | 0.00243 | 0.0353 |
| 14 | `ma_cross_context__cusum_flips_96` | 0.00228 | 0.0110 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 4.78 ✅ |
| `ma_cross_context__parkinson_20` | 4.24 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 3.44 ✅ |
| `ma_cross_context__cusum_net_f` | 3.26 ✅ |
| `ma_cross_context__adx_change_1` | 1.76 ✅ |
| `ma_geometry__bar_range` | 1.65 ✅ |
| `ma_cross_context__adx_14` | 1.58 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.55 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.28 ✅ |
| `ma_geometry__slope_long_3` | 1.19 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.18 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.16 ✅ |
| `ma_geometry__upper_wick` | 1.14 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03694, top_mi=0.0472, max_vif=4.78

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_slope_long_3](plots/joint_ma_geometry_slope_long_3.png)
