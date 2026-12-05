# Feature Lab: pp_dot_ch_mfe24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **92**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_low_m1` | 0.02195 | 0.0212 |
| 2 | `ma_geometry__body` | 0.01343 | 0.0190 |
| 3 | `ma_cross_context__di_plus` | 0.01235 | 0.0046 |
| 4 | `ma_geometry_ext__ma_long_env_pos` | 0.01068 | 0.0230 |
| 5 | `ma_cross_context__dist_low_w2` | 0.00855 | 0.0140 |
| 6 | `ma_cross_context__adx_rank_200` | 0.00825 | 0.0221 |
| 7 | `ma_cross_context__adx_fast_slow` | 0.00579 | 0.0157 |
| 8 | `ma_geometry__slope_long_20` | 0.00548 | 0.0000 |
| 9 | `ma_geometry__dist_max_20` | 0.00460 | 0.0008 |
| 10 | `ma_geometry__dist_pct_rank_200` | 0.00418 | 0.0000 |
| 11 | `ma_geometry__lower_wick` | 0.00402 | 0.0442 |
| 12 | `ma_geometry__approach_gap` | 0.00353 | 0.0149 |
| 13 | `ma_geometry__body_to_range` | 0.00303 | 0.0257 |
| 14 | `ma_cross_context__cusum_last_sign_s` | 0.00280 | 0.0167 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__ma_long_env_pos` | 4.60 ✅ |
| `ma_cross_context__di_plus` | 3.43 ✅ |
| `ma_geometry__slope_long_20` | 2.93 ✅ |
| `ma_geometry__dist_max_20` | 2.75 ✅ |
| `ma_cross_context__dist_low_w2` | 2.46 ✅ |
| `ma_cross_context__dist_low_m1` | 2.10 ✅ |
| `ma_geometry__body` | 1.91 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.60 ✅ |
| `ma_cross_context__adx_rank_200` | 1.36 ✅ |
| `ma_cross_context__cusum_last_sign_s` | 1.30 ✅ |
| `ma_geometry__approach_gap` | 1.25 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.24 ✅ |
| `ma_geometry__lower_wick` | 1.20 ✅ |
| `ma_geometry__body_to_range` | 1.16 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02195, top_mi=0.0442, max_vif=4.60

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

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)
