# Feature Lab: t3_trx_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_cross_context__di_minus` | 0.01606 | 0.0397 |
| 2 | `ma_cross_context__adx_fast_slow` | 0.01189 | 0.0190 |
| 3 | `ma_geometry_ext__px_vs_mid` | 0.01016 | 0.0279 |
| 4 | `ma_geometry__approach_gap` | 0.00593 | 0.0151 |
| 5 | `ma_cross_context__atr_change_10` | 0.00517 | 0.0130 |
| 6 | `ma_geometry_ext__ribbon_width` | 0.00457 | 0.0201 |
| 7 | `ma_geometry_ext__xlong_slope_20` | 0.00393 | 0.0614 |
| 8 | `ma_cross_context__bb_width_rank_200` | 0.00329 | 0.1384 |
| 9 | `ma_cross_context__vol_rank_200` | 0.00328 | 0.1736 |
| 10 | `ma_cross_context__range_w1` | 0.00325 | 0.0257 |
| 11 | `ma_cross_context__di_ratio` | 0.00271 | 0.0367 |
| 12 | `ma_cross_context__cusum_fill_pos_s` | 0.00247 | 0.0198 |
| 13 | `ma_cross_context__pos_in_w1` | 0.00242 | 0.0192 |
| 14 | `ma_cross_context__adx_rank_200` | 0.00231 | 0.0356 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__di_ratio` | 6.19 ⚠️ |
| `ma_cross_context__di_minus` | 5.13 ⚠️ |
| `ma_geometry_ext__px_vs_mid` | 3.40 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.78 ✅ |
| `ma_cross_context__vol_rank_200` | 2.77 ✅ |
| `ma_cross_context__pos_in_w1` | 2.64 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 2.10 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.06 ✅ |
| `ma_cross_context__range_w1` | 2.03 ✅ |
| `ma_cross_context__atr_change_10` | 1.76 ✅ |
| `ma_cross_context__adx_rank_200` | 1.62 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.60 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.29 ✅ |
| `ma_geometry__approach_gap` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01606, top_mi=0.1736, max_vif=6.19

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

![joint_ma_cross_context_adx_fast_slow](plots/joint_ma_cross_context_adx_fast_slow.png)

![joint_ma_cross_context_di_minus](plots/joint_ma_cross_context_di_minus.png)

![joint_ma_geometry_ext_px_vs_mid](plots/joint_ma_geometry_ext_px_vs_mid.png)
