# Feature Lab: pp_near_fa_fe24

**Target:** `ma_cross_path` {'horizon': 24, 'mode': 'fwd_eff', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **97**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__range_w1` | 0.01797 | 0.0303 |
| 2 | `ma_cross_context__cusum_bars_since_f` | 0.01078 | 0.0057 |
| 3 | `ma_cross_context__adx_fast_slow` | 0.00800 | 0.0005 |
| 4 | `ma_cross_context__cusum_net_f` | 0.00613 | 0.0144 |
| 5 | `ma_geometry__lower_wick` | 0.00612 | 0.0521 |
| 6 | `ma_geometry__bar_above_long` | 0.00478 | 0.0202 |
| 7 | `ma_cross_context__cusum_align_f_s` | 0.00426 | 0.0093 |
| 8 | `ma_cross_context__cusum_fill_pos_s` | 0.00374 | 0.0245 |
| 9 | `ma_geometry_ext__mid_vs_long` | 0.00360 | 0.0134 |
| 10 | `ma_geometry_ext__ribbon_width` | 0.00303 | 0.0168 |
| 11 | `ma_cross_context__bars_since_high_w1` | 0.00302 | 0.0161 |
| 12 | `ma_cross_context__dist_high_w1` | 0.00264 | 0.0126 |
| 13 | `ma_cross_context__vol_x_adx` | 0.00235 | 0.0383 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_high_w1` | 3.63 ✅ |
| `ma_cross_context__range_w1` | 2.54 ✅ |
| `ma_geometry__bar_above_long` | 2.41 ✅ |
| `ma_cross_context__bars_since_high_w1` | 2.03 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.85 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.78 ✅ |
| `ma_geometry_ext__mid_vs_long` | 1.46 ✅ |
| `ma_cross_context__cusum_net_f` | 1.34 ✅ |
| `ma_cross_context__vol_x_adx` | 1.25 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.24 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.17 ✅ |
| `ma_geometry__lower_wick` | 1.11 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01797, top_mi=0.0521, max_vif=3.63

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

![joint_ma_cross_context_adx_fast_slow](plots/joint_ma_cross_context_adx_fast_slow.png)

![joint_ma_cross_context_cusum_bars_since_f](plots/joint_ma_cross_context_cusum_bars_since_f.png)

![joint_ma_cross_context_range_w1](plots/joint_ma_cross_context_range_w1.png)
