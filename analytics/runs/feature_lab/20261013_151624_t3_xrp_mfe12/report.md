# Feature Lab: t3_xrp_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'sma'}
**Pair:** `XRP/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.00738 | 0.0306 |
| 2 | `ma_cross_context__vol_rank_200` | 0.00730 | 0.0547 |
| 3 | `ma_cross_context__dist_low_w2` | 0.00718 | 0.0231 |
| 4 | `ma_geometry__lower_wick` | 0.00664 | 0.0202 |
| 5 | `ma_geometry__efficiency_20` | 0.00498 | 0.0185 |
| 6 | `ma_cross_context__pos_in_m1` | 0.00495 | 0.0480 |
| 7 | `ma_cross_context__gap_high_w1_m1` | 0.00495 | 0.0270 |
| 8 | `ma_cross_context__dist_low_w1` | 0.00475 | 0.0329 |
| 9 | `ma_geometry__n_cross_50` | 0.00439 | 0.0308 |
| 10 | `ma_geometry__bar_range` | 0.00433 | 0.0475 |
| 11 | `ma_cross_context__adx_28` | 0.00375 | 0.0444 |
| 12 | `ma_cross_context__cusum_bars_since_f` | 0.00355 | 0.0426 |
| 13 | `ma_geometry__dist_std_20` | 0.00316 | 0.0202 |
| 14 | `ma_geometry__bar_above_long` | 0.00289 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_m1` | 3.02 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 2.50 ✅ |
| `ma_cross_context__dist_low_w1` | 2.44 ✅ |
| `ma_cross_context__vol_rank_200` | 2.15 ✅ |
| `ma_cross_context__dist_low_w2` | 2.12 ✅ |
| `ma_geometry__bar_range` | 1.92 ✅ |
| `ma_cross_context__adx_28` | 1.76 ✅ |
| `ma_geometry__dist_std_20` | 1.70 ✅ |
| `ma_cross_context__parkinson_20` | 1.60 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.46 ✅ |
| `ma_geometry__lower_wick` | 1.41 ✅ |
| `ma_geometry__bar_above_long` | 1.38 ✅ |
| `ma_geometry__efficiency_20` | 1.37 ✅ |
| `ma_geometry__n_cross_50` | 1.17 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00738, top_mi=0.0547, max_vif=3.02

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

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
