# Feature Lab: pp_hbar_fa_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_pos_20` | 0.01045 | 0.0232 |
| 2 | `ma_cross_context__rvol_ratio_10_50` | 0.01018 | 0.0244 |
| 3 | `ma_geometry_ext__px_above_long_frac_50` | 0.00582 | 0.0084 |
| 4 | `ma_cross_context__cusum_bars_since_f` | 0.00546 | 0.0150 |
| 5 | `ma_cross_context__cusum_net_s` | 0.00497 | 0.0244 |
| 6 | `ma_geometry__lower_wick` | 0.00484 | 0.0201 |
| 7 | `ma_cross_context__di_minus` | 0.00408 | 0.0031 |
| 8 | `ma_cross_context__vol_rank_200` | 0.00361 | 0.0098 |
| 9 | `ma_cross_context__cusum_fill_neg_s` | 0.00349 | 0.0649 |
| 10 | `ma_cross_context__cusum_fill_neg_f` | 0.00325 | 0.0056 |
| 11 | `ma_cross_context__gap_low_w1_m1` | 0.00307 | 0.0062 |
| 12 | `ma_geometry__slope_short_r2_10` | 0.00305 | 0.0049 |
| 13 | `ma_cross_context__bars_since_high_w1` | 0.00303 | 0.0028 |
| 14 | `ma_cross_context__pos_in_w2` | 0.00257 | 0.0117 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_net_s` | 5.51 ⚠️ |
| `ma_cross_context__cusum_fill_neg_s` | 4.66 ✅ |
| `ma_cross_context__pos_in_w2` | 3.38 ✅ |
| `ma_geometry_ext__px_above_long_frac_50` | 3.23 ✅ |
| `ma_cross_context__bb_pos_20` | 2.92 ✅ |
| `ma_cross_context__di_minus` | 2.05 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.99 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.83 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.74 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.53 ✅ |
| `ma_cross_context__vol_rank_200` | 1.48 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.21 ✅ |
| `ma_geometry__lower_wick` | 1.15 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01045, top_mi=0.0649, max_vif=5.51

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

![joint_ma_cross_context_bb_pos_20](plots/joint_ma_cross_context_bb_pos_20.png)

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)

![joint_ma_geometry_ext_px_above_long_frac_50](plots/joint_ma_geometry_ext_px_above_long_frac_50.png)
