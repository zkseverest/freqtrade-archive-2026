# Feature Lab: pp_iota_fa_slf36

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 1.5, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_geometry_ext__px_above_short_frac_20` | 0.00843 | 0.0042 |
| 2 | `ma_geometry__slope_short_10` | 0.00723 | 0.0067 |
| 3 | `ma_cross_context__vol_rank_200` | 0.00603 | 0.0263 |
| 4 | `ma_cross_context__cusum_net_f` | 0.00504 | 0.0194 |
| 5 | `ma_cross_context__gap_low_w1_m1` | 0.00460 | 0.0286 |
| 6 | `ma_geometry__upper_wick` | 0.00428 | 0.0175 |
| 7 | `ma_cross_context__cusum_fill_neg_s` | 0.00397 | 0.0036 |
| 8 | `ma_cross_context__adx_rank_200` | 0.00390 | 0.0104 |
| 9 | `ma_cross_context__cusum_bars_since_s` | 0.00377 | 0.0159 |
| 10 | `ma_geometry__dist` | 0.00344 | 0.0195 |
| 11 | `ma_geometry__body_to_range` | 0.00312 | 0.0107 |
| 12 | `ma_cross_context__parkinson_20` | 0.00267 | 0.0052 |
| 13 | `ma_geometry__n_cross_50` | 0.00249 | 0.0353 |
| 14 | `ma_geometry_ext__dist_curv_10` | 0.00235 | 0.0135 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist` | 2.78 ✅ |
| `ma_geometry_ext__dist_curv_10` | 2.50 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 2.08 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.63 ✅ |
| `ma_geometry__slope_short_10` | 1.58 ✅ |
| `ma_cross_context__vol_rank_200` | 1.55 ✅ |
| `ma_cross_context__parkinson_20` | 1.34 ✅ |
| `ma_geometry__body_to_range` | 1.26 ✅ |
| `ma_cross_context__adx_rank_200` | 1.24 ✅ |
| `ma_geometry__upper_wick` | 1.23 ✅ |
| `ma_cross_context__cusum_net_f` | 1.23 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.12 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.10 ✅ |
| `ma_geometry__n_cross_50` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00843, top_mi=0.0353, max_vif=2.78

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_ext_px_above_short_frac_20](plots/joint_ma_geometry_ext_px_above_short_frac_20.png)

![joint_ma_geometry_slope_short_10](plots/joint_ma_geometry_slope_short_10.png)
