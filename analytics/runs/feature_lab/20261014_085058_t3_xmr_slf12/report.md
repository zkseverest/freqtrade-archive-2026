# Feature Lab: t3_xmr_slf12

**Target:** `ma_cross_stop_survival` {'horizon': 12, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `XMR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **95**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__dist_pct_rank_200` | 0.01238 | 0.0000 |
| 2 | `ma_cross_context__vol_rank_200` | 0.00994 | 0.0126 |
| 3 | `ma_geometry__dist` | 0.00700 | 0.0000 |
| 4 | `ma_geometry__dist_lag5` | 0.00588 | 0.0000 |
| 5 | `ma_cross_context__bb_width_rank_200` | 0.00512 | 0.0142 |
| 6 | `ma_geometry__dist_max_20` | 0.00481 | 0.0000 |
| 7 | `ma_geometry__approach_gap` | 0.00467 | 0.0000 |
| 8 | `ma_cross_context__dist_low_w1` | 0.00431 | 0.0066 |
| 9 | `ma_cross_context__vol_x_adx` | 0.00424 | 0.0223 |
| 10 | `ma_cross_context__cusum_fill_neg_f` | 0.00392 | 0.0130 |
| 11 | `ma_cross_context__bb_width_20` | 0.00368 | 0.0226 |
| 12 | `ma_geometry__slope_long_r2_20` | 0.00350 | 0.0000 |
| 13 | `ma_cross_context__atr_change_10` | 0.00322 | 0.0213 |
| 14 | `ma_cross_context__cusum_align_f_s` | 0.00268 | 0.0001 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_rank_200` | 3.61 ✅ |
| `ma_cross_context__vol_rank_200` | 3.16 ✅ |
| `ma_cross_context__vol_x_adx` | 2.39 ✅ |
| `ma_geometry__dist_lag5` | 2.12 ✅ |
| `ma_geometry__dist` | 2.06 ✅ |
| `ma_geometry__dist_max_20` | 2.04 ✅ |
| `ma_cross_context__dist_low_w1` | 1.93 ✅ |
| `ma_cross_context__bb_width_20` | 1.70 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.38 ✅ |
| `ma_cross_context__atr_change_10` | 1.30 ✅ |
| `ma_geometry__approach_gap` | 1.30 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.22 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.10 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01238, top_mi=0.0226, max_vif=3.61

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

![joint_ma_geometry_dist](plots/joint_ma_geometry_dist.png)

![joint_ma_geometry_dist_pct_rank_200](plots/joint_ma_geometry_dist_pct_rank_200.png)
