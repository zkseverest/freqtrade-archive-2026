# Feature Lab: pp_iota_ch_r48

**Target:** `ma_cross_outcome` {'horizon': 48, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 20, 'long': 100, 'kind': 'wma'}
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
| 1 | `ma_cross_context__bars_since_high_w1` | 0.03843 | 0.0741 |
| 2 | `ma_cross_context__gap_high_w1_m1` | 0.01380 | 0.0253 |
| 3 | `ma_cross_context__adx_14` | 0.01289 | 0.0054 |
| 4 | `ma_cross_context__dist_low_w1` | 0.01257 | 0.0271 |
| 5 | `ma_cross_context__range_m1_over_w1` | 0.01246 | 0.0446 |
| 6 | `ma_cross_context__cusum_net_f` | 0.00894 | 0.0249 |
| 7 | `ma_cross_context__cusum_fill_neg_f` | 0.00751 | 0.0398 |
| 8 | `ma_cross_context__squeeze_age` | 0.00739 | 0.0076 |
| 9 | `ma_geometry__lower_wick` | 0.00720 | 0.0420 |
| 10 | `ma_cross_context__adx_change_1` | 0.00661 | 0.0125 |
| 11 | `ma_geometry__dist_pct_rank_200` | 0.00546 | 0.1203 |
| 12 | `ma_geometry__dist_lag1` | 0.00502 | 0.0064 |
| 13 | `ma_geometry__slope_short_streak` | 0.00255 | 0.0564 |
| 14 | `ma_geometry__slope_short_r2_10` | 0.00234 | 0.0491 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_low_w1` | 4.55 ✅ |
| `ma_cross_context__range_m1_over_w1` | 4.25 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 4.01 ✅ |
| `ma_cross_context__cusum_net_f` | 3.23 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 3.14 ✅ |
| `ma_geometry__dist_lag1` | 2.80 ✅ |
| `ma_geometry__slope_short_streak` | 2.54 ✅ |
| `ma_cross_context__adx_14` | 1.46 ✅ |
| `ma_cross_context__squeeze_age` | 1.26 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.18 ✅ |
| `ma_cross_context__adx_change_1` | 1.17 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.13 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.09 ✅ |
| `ma_geometry__lower_wick` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03843, top_mi=0.1203, max_vif=4.55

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

![joint_ma_cross_context_adx_14](plots/joint_ma_cross_context_adx_14.png)

![joint_ma_cross_context_bars_since_high_w1](plots/joint_ma_cross_context_bars_since_high_w1.png)

![joint_ma_cross_context_gap_high_w1_m1](plots/joint_ma_cross_context_gap_high_w1_m1.png)
