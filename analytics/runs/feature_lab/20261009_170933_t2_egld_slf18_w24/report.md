# Feature Lab: t2_egld_slf18_w24

**Target:** `ma_cross_stop_survival` {'horizon': 18, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `EGLD/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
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
| 1 | `ma_cross_context__bb_width_20` | 0.01741 | 0.0152 |
| 2 | `ma_cross_context__dist_high_w2` | 0.01464 | 0.0239 |
| 3 | `ma_cross_context__gap_low_w1_m1` | 0.01376 | 0.0500 |
| 4 | `ma_geometry__dist_std_20` | 0.01341 | 0.0165 |
| 5 | `ma_geometry__slope_short_r2_10` | 0.01227 | 0.0140 |
| 6 | `ma_geometry__dist_max_20` | 0.01179 | 0.0000 |
| 7 | `ma_geometry__dist_pct_rank_200` | 0.00612 | 0.0000 |
| 8 | `ma_geometry__bar_range` | 0.00577 | 0.0000 |
| 9 | `ma_cross_context__cusum_bars_since_f` | 0.00440 | 0.0441 |
| 10 | `ma_cross_context__adx_change_1` | 0.00433 | 0.0153 |
| 11 | `ma_cross_context__cusum_bars_since_s` | 0.00409 | 0.0008 |
| 12 | `ma_geometry__lower_wick` | 0.00392 | 0.0251 |
| 13 | `ma_geometry__slope_short_streak` | 0.00355 | 0.0000 |
| 14 | `ma_geometry__n_cross_100` | 0.00337 | 0.0083 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_max_20` | 2.58 ✅ |
| `ma_geometry__slope_short_streak` | 2.20 ✅ |
| `ma_geometry__bar_range` | 1.96 ✅ |
| `ma_geometry__dist_std_20` | 1.84 ✅ |
| `ma_cross_context__adx_change_1` | 1.63 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.55 ✅ |
| `ma_cross_context__dist_high_w2` | 1.53 ✅ |
| `ma_cross_context__bb_width_20` | 1.43 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.40 ✅ |
| `ma_geometry__lower_wick` | 1.40 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.28 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.26 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.24 ✅ |
| `ma_geometry__n_cross_100` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01741, top_mi=0.0500, max_vif=2.58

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_cross_context_gap_low_w1_m1](plots/joint_ma_cross_context_gap_low_w1_m1.png)
