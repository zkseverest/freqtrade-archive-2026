# Feature Lab: t3_xlm_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `XLM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_low_w2` | 0.05897 | 0.0573 |
| 2 | `ma_geometry__efficiency_20` | 0.01657 | 0.0077 |
| 3 | `ma_cross_context__parkinson_20` | 0.01653 | 0.0039 |
| 4 | `ma_cross_context__bb_width_20` | 0.01651 | 0.0067 |
| 5 | `ma_geometry__lower_wick` | 0.01466 | 0.0355 |
| 6 | `ma_geometry__slope_long_r2_20` | 0.01366 | 0.0109 |
| 7 | `ma_cross_context__adx_rank_200` | 0.00899 | 0.0181 |
| 8 | `ma_geometry__dist_max_20` | 0.00889 | 0.0437 |
| 9 | `ma_geometry__bar_range` | 0.00674 | 0.0514 |
| 10 | `ma_cross_context__range_w1` | 0.00568 | 0.0296 |
| 11 | `ma_geometry__n_cross_100` | 0.00558 | 0.0205 |
| 12 | `ma_cross_context__cusum_fill_pos_f` | 0.00535 | 0.0485 |
| 13 | `ma_geometry__close_pos_in_bar` | 0.00531 | 0.0000 |
| 14 | `ma_cross_context__cusum_bars_since_s` | 0.00461 | 0.0511 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 5.50 ⚠️ |
| `ma_cross_context__parkinson_20` | 4.88 ✅ |
| `ma_geometry__bar_range` | 1.58 ✅ |
| `ma_geometry__efficiency_20` | 1.53 ✅ |
| `ma_geometry__lower_wick` | 1.48 ✅ |
| `ma_cross_context__dist_low_w2` | 1.42 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.37 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.37 ✅ |
| `ma_cross_context__range_w1` | 1.36 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.33 ✅ |
| `ma_cross_context__adx_rank_200` | 1.24 ✅ |
| `ma_geometry__n_cross_100` | 1.11 ✅ |
| `ma_geometry__dist_max_20` | 1.09 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.05897, top_mi=0.0573, max_vif=5.50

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

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)
