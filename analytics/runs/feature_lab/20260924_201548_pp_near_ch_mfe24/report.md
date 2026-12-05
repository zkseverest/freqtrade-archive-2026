# Feature Lab: pp_near_ch_mfe24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__adx_slope_5` | 0.02418 | 0.0140 |
| 2 | `ma_geometry_ext__slope_rank_short_100` | 0.01685 | 0.0272 |
| 3 | `ma_cross_context__bb_width_20` | 0.01614 | 0.0556 |
| 4 | `ma_cross_context__bb_width_rank_200` | 0.01485 | 0.0929 |
| 5 | `ma_cross_context__adx_28` | 0.01350 | 0.0419 |
| 6 | `ma_cross_context__cusum_fill_pos_f` | 0.01234 | 0.0070 |
| 7 | `ma_geometry__body_to_range` | 0.01203 | 0.0000 |
| 8 | `ma_cross_context__squeeze_age` | 0.01166 | 0.0094 |
| 9 | `ma_cross_context__cusum_net_s` | 0.00984 | 0.0541 |
| 10 | `ma_geometry__slope_long_r2_20` | 0.00877 | 0.0151 |
| 11 | `ma_geometry__dist_max_20` | 0.00743 | 0.0110 |
| 12 | `ma_cross_context__adx_fast_slow` | 0.00696 | 0.0155 |
| 13 | `ma_cross_context__cusum_fill_pos_s` | 0.00648 | 0.0405 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_net_s` | 4.53 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 4.07 ✅ |
| `ma_cross_context__adx_28` | 3.14 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.82 ✅ |
| `ma_geometry_ext__slope_rank_short_100` | 2.40 ✅ |
| `ma_cross_context__adx_fast_slow` | 2.14 ✅ |
| `ma_cross_context__bb_width_20` | 1.93 ✅ |
| `ma_geometry__dist_max_20` | 1.66 ✅ |
| `ma_cross_context__adx_slope_5` | 1.54 ✅ |
| `ma_cross_context__squeeze_age` | 1.42 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.20 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.13 ✅ |
| `ma_geometry__body_to_range` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.02418, top_mi=0.0929, max_vif=4.53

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

![joint_ma_cross_context_adx_slope_5](plots/joint_ma_cross_context_adx_slope_5.png)

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_geometry_ext_slope_rank_short_100](plots/joint_ma_geometry_ext_slope_rank_short_100.png)
