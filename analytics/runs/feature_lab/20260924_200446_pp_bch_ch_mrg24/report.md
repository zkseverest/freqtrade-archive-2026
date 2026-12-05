# Feature Lab: pp_bch_ch_mrg24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.5, 'mode': 'margin', 'tp_mult': 6.0, 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__parkinson_20` | 0.03707 | 0.0432 |
| 2 | `ma_geometry__dist_pct` | 0.00674 | 0.0287 |
| 3 | `ma_cross_context__atr_change_10` | 0.00619 | 0.0186 |
| 4 | `ma_geometry_ext__px_vs_xlong` | 0.00568 | 0.0345 |
| 5 | `ma_cross_context__vol_x_adx` | 0.00460 | 0.0200 |
| 6 | `ma_geometry__dist_lag3` | 0.00380 | 0.0049 |
| 7 | `ma_cross_context__bb_width_rank_200` | 0.00374 | 0.0053 |
| 8 | `ma_geometry__dist_lag1` | 0.00369 | 0.0000 |
| 9 | `ma_geometry__bar_above_long` | 0.00300 | 0.0000 |
| 10 | `ma_cross_context__di_plus` | 0.00289 | 0.0145 |
| 11 | `ma_geometry__n_cross_100` | 0.00285 | 0.0090 |
| 12 | `ma_geometry__slope_long_r2_20` | 0.00235 | 0.0557 |
| 13 | `ma_cross_context__range_m1_over_w1` | 0.00209 | 0.0013 |
| 14 | `ma_cross_context__cusum_fill_pos_f` | 0.00193 | 0.0088 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag3` | 5.53 ⚠️ |
| `ma_geometry_ext__px_vs_xlong` | 4.03 ✅ |
| `ma_geometry__dist_lag1` | 3.98 ✅ |
| `ma_geometry__bar_above_long` | 3.59 ✅ |
| `ma_geometry__dist_pct` | 2.64 ✅ |
| `ma_cross_context__di_plus` | 2.35 ✅ |
| `ma_cross_context__vol_x_adx` | 2.32 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.08 ✅ |
| `ma_cross_context__parkinson_20` | 1.65 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.40 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.27 ✅ |
| `ma_cross_context__atr_change_10` | 1.23 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.09 ✅ |
| `ma_geometry__n_cross_100` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03707, top_mi=0.0557, max_vif=5.53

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

![joint_ma_cross_context_atr_change_10](plots/joint_ma_cross_context_atr_change_10.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_dist_pct](plots/joint_ma_geometry_dist_pct.png)
