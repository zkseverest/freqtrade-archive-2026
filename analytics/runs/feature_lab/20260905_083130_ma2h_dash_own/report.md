# Feature Lab: ma2h_dash_own

**Target:** `ma_cross_outcome` {'horizon': 96, 'sl_mult': 3.0, 'tp_mult': 4.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `DASH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__close_pos_in_bar` | 0.00858 | 0.0000 |
| 2 | `ma_cross_context__di_ratio` | 0.00698 | 0.0051 |
| 3 | `ma_geometry__upper_wick` | 0.00581 | 0.0163 |
| 4 | `ma_geometry_ext__slope_short_std_20` | 0.00539 | 0.0122 |
| 5 | `ma_cross_context__vol_rank_200` | 0.00537 | 0.0908 |
| 6 | `ma_cross_context__dist_high_w1` | 0.00436 | 0.0414 |
| 7 | `ma_cross_context__squeeze_age` | 0.00371 | 0.0107 |
| 8 | `ma_geometry_ext__dist_curv_10` | 0.00357 | 0.0362 |
| 9 | `ma_cross_context__cusum_fill_pos_f` | 0.00310 | 0.0109 |
| 10 | `ma_cross_context__range_w1` | 0.00294 | 0.0095 |
| 11 | `ma_geometry__lower_wick` | 0.00234 | 0.0102 |
| 12 | `ma_cross_context__parkinson_20` | 0.00204 | 0.4954 |
| 13 | `ma_geometry__dist_max_20` | 0.00195 | 0.0116 |
| 14 | `ma_cross_context__cusum_bars_since_f` | 0.00181 | 0.0328 |
| 15 | `ma_geometry__dist_min_20` | 0.00148 | 0.0085 |
| 16 | `ma_cross_context__cusum_rate_96` | 0.00138 | 0.0956 |
| 17 | `ma_cross_context__di_agree_dir` | 0.00040 | 0.0029 |
| 18 | `ma_cross_context__cusum_last_sign_s` | 0.00014 | 0.0065 |
| 19 | `ma_geometry__n_cross_100` | 0.00011 | 0.0477 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_high_w1` | 3.99 ✅ |
| `ma_geometry__dist_min_20` | 3.51 ✅ |
| `ma_geometry_ext__dist_curv_10` | 3.26 ✅ |
| `ma_cross_context__range_w1` | 3.20 ✅ |
| `ma_cross_context__di_ratio` | 3.19 ✅ |
| `ma_geometry__dist_max_20` | 2.98 ✅ |
| `ma_geometry__close_pos_in_bar` | 2.16 ✅ |
| `ma_cross_context__vol_rank_200` | 2.12 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.78 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.64 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.53 ✅ |
| `ma_cross_context__squeeze_age` | 1.51 ✅ |
| `ma_cross_context__parkinson_20` | 1.50 ✅ |
| `ma_geometry__lower_wick` | 1.37 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.33 ✅ |
| `ma_geometry__upper_wick` | 1.31 ✅ |
| `ma_geometry__n_cross_100` | 1.18 ✅ |
| `ma_cross_context__cusum_last_sign_s` | 1.17 ✅ |
| `ma_cross_context__di_agree_dir` | 1.17 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.00858, top_mi=0.4954, max_vif=3.99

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

![joint_ma_cross_context_di_ratio](plots/joint_ma_cross_context_di_ratio.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
