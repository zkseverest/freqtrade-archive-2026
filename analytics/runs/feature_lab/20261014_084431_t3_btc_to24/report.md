# Feature Lab: t3_btc_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `BTC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.10060 | 0.1213 |
| 2 | `ma_cross_context__vol_rank_200` | 0.01908 | 0.0673 |
| 3 | `ma_cross_context__dist_high_w2` | 0.01465 | 0.0089 |
| 4 | `ma_cross_context__atr_change_10` | 0.00997 | 0.0118 |
| 5 | `ma_cross_context__range_m1_over_w1` | 0.00952 | 0.0232 |
| 6 | `ma_cross_context__vol_x_adx` | 0.00691 | 0.0669 |
| 7 | `ma_cross_context__bb_width_20` | 0.00678 | 0.0647 |
| 8 | `ma_geometry__slope_long_20` | 0.00493 | 0.0000 |
| 9 | `ma_geometry__dist_acc` | 0.00483 | 0.0000 |
| 10 | `ma_cross_context__adx_slope_5` | 0.00466 | 0.0038 |
| 11 | `ma_geometry__dist_pct_rank_200` | 0.00449 | 0.0685 |
| 12 | `ma_cross_context__cusum_fill_pos_f` | 0.00440 | 0.0060 |
| 13 | `ma_geometry__bar_range` | 0.00407 | 0.0264 |
| 14 | `ma_cross_context__cusum_fill_neg_f` | 0.00320 | 0.0586 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 5.39 ⚠️ |
| `ma_cross_context__parkinson_20` | 4.99 ✅ |
| `ma_cross_context__vol_rank_200` | 2.75 ✅ |
| `ma_cross_context__vol_x_adx` | 2.70 ✅ |
| `ma_cross_context__dist_high_w2` | 1.49 ✅ |
| `ma_cross_context__atr_change_10` | 1.36 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.36 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.33 ✅ |
| `ma_geometry__slope_long_20` | 1.30 ✅ |
| `ma_geometry__bar_range` | 1.29 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.24 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.21 ✅ |
| `ma_geometry__dist_acc` | 1.17 ✅ |
| `ma_cross_context__adx_slope_5` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.10060, top_mi=0.1213, max_vif=5.39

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

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
