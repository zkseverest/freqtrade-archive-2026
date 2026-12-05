# Feature Lab: pp_iota_ch_pct36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'pct', 'short': 20, 'long': 100, 'kind': 'wma'}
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
| 1 | `ma_cross_context__bars_since_high_w1` | 0.08051 | 0.0538 |
| 2 | `ma_cross_context__cusum_net_f` | 0.04355 | 0.0590 |
| 3 | `ma_geometry__slope_short_r2_10` | 0.01511 | 0.0047 |
| 4 | `ma_cross_context__cusum_fill_neg_s` | 0.01334 | 0.0961 |
| 5 | `ma_cross_context__range_w1` | 0.01274 | 0.0028 |
| 6 | `ma_cross_context__di_plus` | 0.01003 | 0.0431 |
| 7 | `ma_cross_context__adx_slope_5` | 0.00665 | 0.0166 |
| 8 | `ma_cross_context__adx_28` | 0.00613 | 0.0180 |
| 9 | `ma_geometry__dist_pct_rank_200` | 0.00559 | 0.1064 |
| 10 | `ma_geometry__n_cross_100` | 0.00539 | 0.0000 |
| 11 | `ma_cross_context__di_minus` | 0.00469 | 0.0123 |
| 12 | `ma_geometry_ext__dist_reg_r2_10` | 0.00420 | 0.0297 |
| 13 | `ma_cross_context__atr_change_10` | 0.00369 | 0.0271 |
| 14 | `ma_cross_context__cusum_fill_neg_f` | 0.00289 | 0.0295 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__dist_reg_r2_10` | 4.34 ✅ |
| `ma_geometry__slope_short_r2_10` | 4.12 ✅ |
| `ma_cross_context__cusum_net_f` | 3.13 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 3.04 ✅ |
| `ma_cross_context__di_plus` | 2.91 ✅ |
| `ma_cross_context__di_minus` | 2.77 ✅ |
| `ma_cross_context__atr_change_10` | 1.58 ✅ |
| `ma_cross_context__range_w1` | 1.48 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.44 ✅ |
| `ma_cross_context__adx_28` | 1.43 ✅ |
| `ma_geometry__n_cross_100` | 1.32 ✅ |
| `ma_cross_context__adx_slope_5` | 1.24 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.18 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.08051, top_mi=0.1064, max_vif=4.34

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

![joint_ma_cross_context_cusum_net_f](plots/joint_ma_cross_context_cusum_net_f.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
