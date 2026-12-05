# Feature Lab: fn3_QTUM_slf

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 1.5, 'mode': 'sl_first', 'short': 5, 'long': 20, 'kind': 'sma', 'tp_mult': 4.0}
**Pair:** `QTUM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__dist_high_m1` | 0.00708 | 0.0121 |
| 2 | `ma_cross_context__range_m1_over_w1` | 0.00663 | 0.0025 |
| 3 | `ma_cross_context__bb_width_rank_200` | 0.00591 | 0.0010 |
| 4 | `ma_geometry__dist_acc` | 0.00559 | 0.0042 |
| 5 | `ma_cross_context__dist_low_w2` | 0.00499 | 0.0015 |
| 6 | `ma_geometry__slope_short_streak` | 0.00452 | 0.0112 |
| 7 | `ma_cross_context__pos_in_w1` | 0.00368 | 0.0171 |
| 8 | `ma_cross_context__adx_fast_slow` | 0.00322 | 0.0218 |
| 9 | `ma_cross_context__atr_ratio_7_28` | 0.00262 | 0.0117 |
| 10 | `ma_geometry__upper_wick` | 0.00220 | 0.0000 |
| 11 | `ma_cross_context__cusum_fill_pos_f` | 0.00137 | 0.0199 |
| 12 | `ma_cross_context__cusum_flips_96` | 0.00061 | 0.0022 |
| 13 | `ma_cross_context__dist_low_w1` | 0.00060 | 0.0210 |
| 14 | `ma_cross_context__cusum_fill_neg_s` | 0.00039 | 0.0112 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_low_w1` | 5.59 ⚠️ |
| `ma_cross_context__pos_in_w1` | 4.31 ✅ |
| `ma_cross_context__range_m1_over_w1` | 3.19 ✅ |
| `ma_cross_context__dist_high_m1` | 3.09 ✅ |
| `ma_cross_context__dist_low_w2` | 2.72 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.54 ✅ |
| `ma_geometry__dist_acc` | 1.42 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.28 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.27 ✅ |
| `ma_geometry__slope_short_streak` | 1.25 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.18 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.18 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.17 ✅ |
| `ma_geometry__upper_wick` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00708, top_mi=0.0218, max_vif=5.59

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

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_cross_context_dist_high_m1](plots/joint_ma_cross_context_dist_high_m1.png)

![joint_ma_cross_context_range_m1_over_w1](plots/joint_ma_cross_context_range_m1_over_w1.png)
