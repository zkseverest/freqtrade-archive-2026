# Feature Lab: t3_bnb_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `BNB/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **89**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_rank_200` | 0.03155 | 0.0496 |
| 2 | `ma_cross_context__di_plus` | 0.02110 | 0.0049 |
| 3 | `ma_cross_context__dist_low_m1` | 0.01044 | 0.0155 |
| 4 | `ma_geometry__bar_range` | 0.00962 | 0.0000 |
| 5 | `ma_cross_context__parkinson_20` | 0.00679 | 0.0135 |
| 6 | `ma_geometry__lower_wick` | 0.00608 | 0.0000 |
| 7 | `ma_geometry__close_pos_in_bar` | 0.00597 | 0.0000 |
| 8 | `ma_cross_context__bb_width_rank_200` | 0.00591 | 0.0983 |
| 9 | `ma_geometry__efficiency_20` | 0.00571 | 0.0000 |
| 10 | `ma_cross_context__pos_in_w1` | 0.00502 | 0.0400 |
| 11 | `ma_geometry__dist_z_50` | 0.00495 | 0.0000 |
| 12 | `ma_cross_context__atr_change_10` | 0.00434 | 0.0218 |
| 13 | `ma_geometry_ext__px_above_short_frac_20` | 0.00333 | 0.0223 |
| 14 | `ma_cross_context__atr_ratio_7_28` | 0.00266 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__atr_ratio_7_28` | 3.59 ✅ |
| `ma_cross_context__atr_change_10` | 3.52 ✅ |
| `ma_cross_context__vol_rank_200` | 3.30 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.66 ✅ |
| `ma_cross_context__pos_in_w1` | 2.65 ✅ |
| `ma_geometry__dist_z_50` | 2.45 ✅ |
| `ma_cross_context__di_plus` | 2.17 ✅ |
| `ma_geometry__bar_range` | 1.89 ✅ |
| `ma_geometry__lower_wick` | 1.68 ✅ |
| `ma_cross_context__parkinson_20` | 1.62 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.50 ✅ |
| `ma_cross_context__dist_low_m1` | 1.48 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.28 ✅ |
| `ma_geometry__efficiency_20` | 1.21 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03155, top_mi=0.0983, max_vif=3.59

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

![joint_ma_cross_context_di_plus](plots/joint_ma_cross_context_di_plus.png)

![joint_ma_cross_context_dist_low_m1](plots/joint_ma_cross_context_dist_low_m1.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
