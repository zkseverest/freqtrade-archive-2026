# Feature Lab: fn3_TRX_slf

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 1.5, 'mode': 'sl_first', 'short': 5, 'long': 20, 'kind': 'wma', 'tp_mult': 4.0}
**Pair:** `TRX/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **99**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__cusum_fill_neg_f` | 0.00878 | 0.0142 |
| 2 | `ma_cross_context__vol_rank_200` | 0.00846 | 0.0294 |
| 3 | `ma_cross_context__di_plus` | 0.00660 | 0.0143 |
| 4 | `ma_geometry_ext__dist_curv_10` | 0.00475 | 0.0079 |
| 5 | `ma_cross_context__adx_rank_200` | 0.00381 | 0.0069 |
| 6 | `ma_geometry_ext__slope_short_std_20` | 0.00288 | 0.0002 |
| 7 | `ma_geometry__max_div_since_cross` | 0.00277 | 0.0187 |
| 8 | `ma_cross_context__pos_in_w1` | 0.00252 | 0.0176 |
| 9 | `ma_cross_context__cusum_bars_since_s` | 0.00233 | 0.0146 |
| 10 | `ma_cross_context__dist_low_w1` | 0.00232 | 0.0033 |
| 11 | `ma_geometry_ext__atr_vs_dist` | 0.00223 | 0.0159 |
| 12 | `ma_geometry__slope_short_10` | 0.00218 | 0.0000 |
| 13 | `ma_geometry__dist_std_20` | 0.00207 | 0.0000 |
| 14 | `ma_cross_context__dist_low_w2` | 0.00202 | 0.0179 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__max_div_since_cross` | 4.56 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 4.27 ✅ |
| `ma_geometry__dist_std_20` | 3.43 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 3.39 ✅ |
| `ma_cross_context__dist_low_w1` | 3.31 ✅ |
| `ma_cross_context__pos_in_w1` | 3.29 ✅ |
| `ma_cross_context__dist_low_w2` | 1.96 ✅ |
| `ma_cross_context__di_plus` | 1.82 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.57 ✅ |
| `ma_geometry_ext__dist_curv_10` | 1.45 ✅ |
| `ma_cross_context__vol_rank_200` | 1.37 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.18 ✅ |
| `ma_cross_context__adx_rank_200` | 1.16 ✅ |
| `ma_geometry__slope_short_10` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00878, top_mi=0.0294, max_vif=4.56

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

![joint_ma_cross_context_cusum_fill_neg_f](plots/joint_ma_cross_context_cusum_fill_neg_f.png)

![joint_ma_cross_context_di_plus](plots/joint_ma_cross_context_di_plus.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
