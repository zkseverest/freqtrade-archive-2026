# Feature Lab: t3_xrp_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 8, 'long': 34, 'kind': 'sma'}
**Pair:** `XRP/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **95**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__atr_ratio_7_28` | 0.01278 | 0.0437 |
| 2 | `ma_cross_context__cusum_fill_pos_s` | 0.00806 | 0.0267 |
| 3 | `ma_cross_context__dist_low_m1` | 0.00551 | 0.0255 |
| 4 | `ma_cross_context__cusum_bars_since_f` | 0.00503 | 0.0296 |
| 5 | `ma_geometry__dist_acc` | 0.00425 | 0.0000 |
| 6 | `ma_cross_context__adx_28` | 0.00364 | 0.0473 |
| 7 | `ma_cross_context__gap_high_w1_m1` | 0.00301 | 0.0204 |
| 8 | `ma_cross_context__bars_since_low_w1` | 0.00283 | 0.0563 |
| 9 | `ma_geometry__n_cross_50` | 0.00250 | 0.0192 |
| 10 | `ma_cross_context__dist_high_w1` | 0.00237 | 0.0114 |
| 11 | `ma_geometry__slope_short_r2_10` | 0.00217 | 0.0183 |
| 12 | `ma_cross_context__cusum_fill_pos_f` | 0.00176 | 0.0385 |
| 13 | `ma_cross_context__range_m1_over_w1` | 0.00138 | 0.0153 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__range_m1_over_w1` | 3.68 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 2.51 ✅ |
| `ma_cross_context__dist_low_m1` | 2.03 ✅ |
| `ma_cross_context__dist_high_w1` | 1.59 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.57 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.55 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.53 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.32 ✅ |
| `ma_geometry__dist_acc` | 1.31 ✅ |
| `ma_cross_context__adx_28` | 1.28 ✅ |
| `ma_geometry__n_cross_50` | 1.20 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.19 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01278, top_mi=0.0563, max_vif=3.68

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

![joint_ma_cross_context_atr_ratio_7_28](plots/joint_ma_cross_context_atr_ratio_7_28.png)

![joint_ma_cross_context_cusum_fill_pos_s](plots/joint_ma_cross_context_cusum_fill_pos_s.png)

![joint_ma_cross_context_dist_low_m1](plots/joint_ma_cross_context_dist_low_m1.png)
