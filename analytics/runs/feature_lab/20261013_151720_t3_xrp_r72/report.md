# Feature Lab: t3_xrp_r72

**Target:** `ma_cross_outcome` {'horizon': 72, 'sl_mult': 2.5, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 8, 'long': 34, 'kind': 'sma'}
**Pair:** `XRP/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__pos_in_m1` | 0.01054 | 0.0100 |
| 2 | `ma_geometry__body_to_range` | 0.00851 | 0.0170 |
| 3 | `ma_cross_context__gap_low_w1_m1` | 0.00796 | 0.0243 |
| 4 | `ma_geometry_ext__ribbon_width` | 0.00784 | 0.0000 |
| 5 | `ma_cross_context__adx_rank_200` | 0.00640 | 0.0013 |
| 6 | `ma_geometry__bar_range` | 0.00592 | 0.0000 |
| 7 | `ma_cross_context__cusum_rate_96` | 0.00494 | 0.1303 |
| 8 | `ma_cross_context__bars_since_low_w1` | 0.00424 | 0.0548 |
| 9 | `ma_cross_context__atr_ratio_7_28` | 0.00412 | 0.0127 |
| 10 | `ma_cross_context__adx_28` | 0.00397 | 0.0215 |
| 11 | `ma_cross_context__vol_rank_200` | 0.00383 | 0.2022 |
| 12 | `ma_cross_context__atr_change_10` | 0.00307 | 0.0596 |
| 13 | `ma_geometry__dist_pct_rank_200` | 0.00303 | 0.0000 |
| 14 | `ma_cross_context__cusum_bars_since_f` | 0.00280 | 0.0248 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__atr_ratio_7_28` | 3.44 ✅ |
| `ma_cross_context__atr_change_10` | 3.30 ✅ |
| `ma_cross_context__vol_rank_200` | 2.33 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 2.14 ✅ |
| `ma_cross_context__adx_28` | 2.07 ✅ |
| `ma_cross_context__pos_in_m1` | 1.80 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.75 ✅ |
| `ma_cross_context__adx_rank_200` | 1.59 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.58 ✅ |
| `ma_geometry__bar_range` | 1.54 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.51 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.38 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.20 ✅ |
| `ma_geometry__body_to_range` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01054, top_mi=0.2022, max_vif=3.44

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

![joint_ma_cross_context_gap_low_w1_m1](plots/joint_ma_cross_context_gap_low_w1_m1.png)

![joint_ma_cross_context_pos_in_m1](plots/joint_ma_cross_context_pos_in_m1.png)

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)
