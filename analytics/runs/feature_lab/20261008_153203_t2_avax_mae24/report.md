# Feature Lab: t2_avax_mae24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `AVAX/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__cusum_fill_pos_f` | 0.02427 | 0.0639 |
| 2 | `ma_geometry__approach_gap` | 0.01093 | 0.0000 |
| 3 | `ma_cross_context__dist_high_w2` | 0.00926 | 0.0061 |
| 4 | `ma_geometry__dist_pct_rank_200` | 0.00735 | 0.0119 |
| 5 | `ma_geometry__upper_wick` | 0.00627 | 0.0000 |
| 6 | `ma_geometry__close_pos_in_bar` | 0.00567 | 0.0212 |
| 7 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00453 | 0.0234 |
| 8 | `ma_cross_context__cusum_bars_since_f` | 0.00441 | 0.0035 |
| 9 | `ma_geometry_ext__xlong_slope_20` | 0.00439 | 0.0213 |
| 10 | `ma_cross_context__di_agree_dir` | 0.00431 | 0.0009 |
| 11 | `ma_geometry__slope_long_10` | 0.00420 | 0.0000 |
| 12 | `ma_geometry__lower_wick` | 0.00303 | 0.0291 |
| 13 | `ma_geometry__prev_state_len` | 0.00287 | 0.0000 |
| 14 | `ma_geometry__dist_lag1` | 0.00269 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag1` | 4.22 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 2.57 ✅ |
| `ma_geometry__close_pos_in_bar` | 2.32 ✅ |
| `ma_geometry__slope_long_10` | 2.08 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.98 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.94 ✅ |
| `ma_geometry__prev_state_len` | 1.57 ✅ |
| `ma_cross_context__dist_high_w2` | 1.56 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.52 ✅ |
| `ma_geometry__approach_gap` | 1.47 ✅ |
| `ma_geometry__lower_wick` | 1.41 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.27 ✅ |
| `ma_geometry__upper_wick` | 1.21 ✅ |
| `ma_cross_context__di_agree_dir` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02427, top_mi=0.0639, max_vif=4.22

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

![joint_ma_cross_context_cusum_fill_pos_f](plots/joint_ma_cross_context_cusum_fill_pos_f.png)

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_geometry_approach_gap](plots/joint_ma_geometry_approach_gap.png)
