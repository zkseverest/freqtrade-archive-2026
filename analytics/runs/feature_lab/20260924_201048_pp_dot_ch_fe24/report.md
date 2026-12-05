# Feature Lab: pp_dot_ch_fe24

**Target:** `ma_cross_path` {'horizon': 24, 'mode': 'fwd_eff', 'short': 10, 'long': 50, 'kind': 'sma'}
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
| 1 | `ma_cross_context__atr_ratio_7_28` | 0.01824 | 0.0059 |
| 2 | `ma_cross_context__cusum_fill_pos_f` | 0.01210 | 0.0351 |
| 3 | `ma_geometry__n_cross_100` | 0.01136 | 0.0186 |
| 4 | `ma_cross_context__cusum_rate_96` | 0.01090 | 0.0535 |
| 5 | `ma_geometry_ext__px_above_short_frac_20` | 0.00908 | 0.0222 |
| 6 | `ma_geometry__dist_max_20` | 0.00764 | 0.0404 |
| 7 | `ma_cross_context__adx_fast_slow` | 0.00576 | 0.0276 |
| 8 | `ma_cross_context__adx_slope_5` | 0.00437 | 0.0415 |
| 9 | `ma_cross_context__cusum_align_f_s` | 0.00370 | 0.0097 |
| 10 | `ma_cross_context__squeeze_age` | 0.00364 | 0.0085 |
| 11 | `ma_cross_context__vol_rank_200` | 0.00360 | 0.0396 |
| 12 | `ma_cross_context__cusum_flips_96` | 0.00297 | 0.0449 |
| 13 | `ma_cross_context__cusum_fill_neg_f` | 0.00189 | 0.0685 |
| 14 | `ma_geometry__slope_short_streak` | 0.00153 | 0.0217 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_short_streak` | 2.64 ✅ |
| `ma_geometry__dist_max_20` | 2.58 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 2.36 ✅ |
| `ma_cross_context__cusum_rate_96` | 2.24 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.88 ✅ |
| `ma_cross_context__vol_rank_200` | 1.66 ✅ |
| `ma_cross_context__adx_slope_5` | 1.53 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.52 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.44 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.35 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.33 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.24 ✅ |
| `ma_cross_context__squeeze_age` | 1.18 ✅ |
| `ma_geometry__n_cross_100` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01824, top_mi=0.0685, max_vif=2.64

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

![joint_ma_cross_context_atr_ratio_7_28](plots/joint_ma_cross_context_atr_ratio_7_28.png)

![joint_ma_cross_context_cusum_fill_pos_f](plots/joint_ma_cross_context_cusum_fill_pos_f.png)

![joint_ma_geometry_n_cross_100](plots/joint_ma_geometry_n_cross_100.png)
