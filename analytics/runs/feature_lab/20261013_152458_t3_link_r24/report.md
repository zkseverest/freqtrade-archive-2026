# Feature Lab: t3_link_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 3.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 40, 'kind': 'sma'}
**Pair:** `LINK/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **92**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__gap_high_w1_m1` | 0.02273 | 0.0748 |
| 2 | `ma_cross_context__rvol_ratio_10_50` | 0.01470 | 0.0308 |
| 3 | `ma_cross_context__cusum_fill_pos_s` | 0.00902 | 0.0055 |
| 4 | `ma_cross_context__adx_14` | 0.00878 | 0.0266 |
| 5 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00688 | 0.0350 |
| 6 | `ma_geometry__approach_gap` | 0.00648 | 0.0092 |
| 7 | `ma_cross_context__atr_change_10` | 0.00643 | 0.0249 |
| 8 | `ma_cross_context__pos_in_m1` | 0.00629 | 0.0191 |
| 9 | `ma_cross_context__pos_in_w2` | 0.00548 | 0.0052 |
| 10 | `ma_cross_context__cusum_net_f` | 0.00343 | 0.0061 |
| 11 | `ma_geometry__dist_acc` | 0.00303 | 0.0071 |
| 12 | `ma_cross_context__cusum_rate_96` | 0.00302 | 0.1258 |
| 13 | `ma_geometry__close_pos_in_bar` | 0.00263 | 0.0348 |
| 14 | `ma_geometry__dist_pct_rank_200` | 0.00257 | 0.0149 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_m1` | 5.54 ⚠️ |
| `ma_cross_context__gap_high_w1_m1` | 3.13 ✅ |
| `ma_cross_context__pos_in_w2` | 3.03 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.99 ✅ |
| `ma_cross_context__atr_change_10` | 1.86 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.66 ✅ |
| `ma_geometry__dist_acc` | 1.56 ✅ |
| `ma_cross_context__cusum_net_f` | 1.38 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.37 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.36 ✅ |
| `ma_cross_context__adx_14` | 1.25 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.22 ✅ |
| `ma_geometry__approach_gap` | 1.20 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02273, top_mi=0.1258, max_vif=5.54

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

![joint_ma_cross_context_cusum_fill_pos_s](plots/joint_ma_cross_context_cusum_fill_pos_s.png)

![joint_ma_cross_context_gap_high_w1_m1](plots/joint_ma_cross_context_gap_high_w1_m1.png)

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)
