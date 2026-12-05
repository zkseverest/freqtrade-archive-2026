# Feature Lab: pp_dot_fa_r48

**Target:** `ma_cross_outcome` {'horizon': 48, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__bars_since_low_w1` | 0.01107 | 0.0304 |
| 2 | `ma_cross_context__pos_in_w1` | 0.00915 | 0.0129 |
| 3 | `ma_cross_context__vol_rank_200` | 0.00889 | 0.2232 |
| 4 | `ma_cross_context__di_ratio` | 0.00741 | 0.0350 |
| 5 | `ma_geometry__dist_z_50` | 0.00617 | 0.0284 |
| 6 | `ma_cross_context__dist_high_w2` | 0.00529 | 0.0315 |
| 7 | `ma_cross_context__adx_14` | 0.00521 | 0.0198 |
| 8 | `ma_cross_context__bb_pos_20` | 0.00484 | 0.0129 |
| 9 | `ma_geometry__bar_range` | 0.00436 | 0.0588 |
| 10 | `ma_geometry__upper_wick` | 0.00393 | 0.0079 |
| 11 | `ma_cross_context__cusum_fill_neg_s` | 0.00392 | 0.0421 |
| 12 | `ma_geometry__dist_max_20` | 0.00386 | 0.0176 |
| 13 | `ma_geometry__slope_short_10` | 0.00370 | 0.0067 |
| 14 | `ma_cross_context__pos_in_m1` | 0.00339 | 0.0624 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w1` | 3.88 ✅ |
| `ma_cross_context__bb_pos_20` | 3.60 ✅ |
| `ma_cross_context__di_ratio` | 3.25 ✅ |
| `ma_geometry__dist_z_50` | 3.04 ✅ |
| `ma_cross_context__dist_high_w2` | 2.61 ✅ |
| `ma_cross_context__pos_in_m1` | 2.34 ✅ |
| `ma_cross_context__bars_since_low_w1` | 2.16 ✅ |
| `ma_geometry__dist_max_20` | 2.13 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.67 ✅ |
| `ma_cross_context__adx_14` | 1.41 ✅ |
| `ma_cross_context__vol_rank_200` | 1.30 ✅ |
| `ma_geometry__upper_wick` | 1.12 ✅ |
| `ma_geometry__bar_range` | 1.11 ✅ |
| `ma_geometry__slope_short_10` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01107, top_mi=0.2232, max_vif=3.88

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

![joint_ma_cross_context_bars_since_low_w1](plots/joint_ma_cross_context_bars_since_low_w1.png)

![joint_ma_cross_context_pos_in_w1](plots/joint_ma_cross_context_pos_in_w1.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
