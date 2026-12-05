# Feature Lab: pp_iota_ch_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 20, 'long': 100, 'kind': 'wma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__cusum_net_f` | 0.02624 | 0.0447 |
| 2 | `ma_cross_context__adx_change_1` | 0.01884 | 0.1098 |
| 3 | `ma_cross_context__parkinson_20` | 0.01655 | 0.0412 |
| 4 | `ma_cross_context__bars_since_high_w1` | 0.01433 | 0.0625 |
| 5 | `ma_geometry_ext__xlong_slope_20` | 0.01417 | 0.0102 |
| 6 | `ma_geometry__slope_long_3` | 0.01227 | 0.0344 |
| 7 | `ma_geometry_ext__dist_curv_10` | 0.01219 | 0.0011 |
| 8 | `ma_cross_context__bb_width_20` | 0.00997 | 0.0258 |
| 9 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00879 | 0.0397 |
| 10 | `ma_cross_context__adx_14` | 0.00786 | 0.0231 |
| 11 | `ma_cross_context__adx_rank_200` | 0.00627 | 0.0306 |
| 12 | `ma_cross_context__cusum_fill_neg_s` | 0.00328 | 0.0235 |
| 13 | `ma_geometry__dist_pct_rank_200` | 0.00202 | 0.0143 |
| 14 | `ma_geometry__dist_std_20` | 0.00199 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_3` | 4.71 ✅ |
| `ma_cross_context__bb_width_20` | 4.70 ✅ |
| `ma_geometry_ext__dist_curv_10` | 4.43 ✅ |
| `ma_cross_context__adx_14` | 3.51 ✅ |
| `ma_cross_context__parkinson_20` | 3.51 ✅ |
| `ma_cross_context__adx_rank_200` | 3.16 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 1.71 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.40 ✅ |
| `ma_geometry__dist_std_20` | 1.39 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.34 ✅ |
| `ma_cross_context__cusum_net_f` | 1.29 ✅ |
| `ma_cross_context__adx_change_1` | 1.26 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.23 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02624, top_mi=0.1098, max_vif=4.71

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

![joint_ma_cross_context_adx_change_1](plots/joint_ma_cross_context_adx_change_1.png)

![joint_ma_cross_context_cusum_net_f](plots/joint_ma_cross_context_cusum_net_f.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)
