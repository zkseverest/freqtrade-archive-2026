# Feature Lab: pp_dot_fa_fe24

**Target:** `ma_cross_path` {'horizon': 24, 'mode': 'fwd_eff', 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__adx_rank_200` | 0.02049 | 0.0028 |
| 2 | `ma_cross_context__dist_high_w2` | 0.01954 | 0.0272 |
| 3 | `ma_cross_context__dist_high_m1` | 0.00827 | 0.0185 |
| 4 | `ma_cross_context__bb_width_20` | 0.00440 | 0.0039 |
| 5 | `ma_cross_context__cusum_rate_96` | 0.00336 | 0.0238 |
| 6 | `ma_cross_context__dist_high_w1` | 0.00335 | 0.0455 |
| 7 | `ma_cross_context__parkinson_20` | 0.00329 | 0.0408 |
| 8 | `ma_cross_context__atr_ratio_7_28` | 0.00322 | 0.0166 |
| 9 | `ma_cross_context__dist_low_m1` | 0.00310 | 0.0014 |
| 10 | `ma_geometry__dist_pct_rank_200` | 0.00308 | 0.0000 |
| 11 | `ma_geometry_ext__px_vs_xlong` | 0.00306 | 0.0000 |
| 12 | `ma_geometry_ext__curv_long_10` | 0.00192 | 0.0019 |
| 13 | `ma_geometry__upper_wick` | 0.00186 | 0.0000 |
| 14 | `ma_cross_context__cusum_bars_since_f` | 0.00173 | 0.0342 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_high_w2` | 3.34 ✅ |
| `ma_cross_context__parkinson_20` | 3.34 ✅ |
| `ma_cross_context__dist_high_w1` | 3.29 ✅ |
| `ma_cross_context__bb_width_20` | 3.28 ✅ |
| `ma_cross_context__dist_high_m1` | 2.50 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 2.03 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.60 ✅ |
| `ma_cross_context__dist_low_m1` | 1.41 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.37 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.33 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.32 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.27 ✅ |
| `ma_cross_context__adx_rank_200` | 1.27 ✅ |
| `ma_geometry__upper_wick` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02049, top_mi=0.0455, max_vif=3.34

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

![joint_ma_cross_context_adx_rank_200](plots/joint_ma_cross_context_adx_rank_200.png)

![joint_ma_cross_context_dist_high_m1](plots/joint_ma_cross_context_dist_high_m1.png)

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)
