# Feature Lab: pp_bch_kza_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__lower_wick` | 0.01467 | 0.0104 |
| 2 | `ma_cross_context__gap_high_w1_m1` | 0.01379 | 0.0609 |
| 3 | `ma_cross_context__cusum_fill_neg_s` | 0.00879 | 0.0081 |
| 4 | `ma_cross_context__dist_high_w2` | 0.00774 | 0.0299 |
| 5 | `ma_geometry_ext__px_vs_xlong` | 0.00709 | 0.0188 |
| 6 | `ma_cross_context__bars_since_high_w1` | 0.00678 | 0.0283 |
| 7 | `ma_geometry__dist_pct_rank_200` | 0.00661 | 0.0099 |
| 8 | `ma_cross_context__cusum_fill_pos_s` | 0.00573 | 0.0488 |
| 9 | `ma_cross_context__squeeze_age` | 0.00538 | 0.0654 |
| 10 | `ma_cross_context__range_w1` | 0.00525 | 0.0236 |
| 11 | `ma_geometry_ext__px_vs_mid` | 0.00519 | 0.0162 |
| 12 | `ma_geometry__close_pos_in_bar` | 0.00472 | 0.0182 |
| 13 | `ma_cross_context__dist_low_m1` | 0.00413 | 0.0174 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 8.19 ⚠️ |
| `ma_geometry_ext__px_vs_mid` | 7.75 ⚠️ |
| `ma_cross_context__dist_high_w2` | 2.68 ✅ |
| `ma_geometry__close_pos_in_bar` | 2.26 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.79 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.69 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.69 ✅ |
| `ma_cross_context__dist_low_m1` | 1.60 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.47 ✅ |
| `ma_cross_context__range_w1` | 1.36 ✅ |
| `ma_geometry__lower_wick` | 1.32 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.23 ✅ |
| `ma_cross_context__squeeze_age` | 1.22 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01467, top_mi=0.0654, max_vif=8.19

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

![joint_ma_cross_context_cusum_fill_neg_s](plots/joint_ma_cross_context_cusum_fill_neg_s.png)

![joint_ma_cross_context_gap_high_w1_m1](plots/joint_ma_cross_context_gap_high_w1_m1.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
