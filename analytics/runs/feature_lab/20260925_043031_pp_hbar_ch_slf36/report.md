# Feature Lab: pp_hbar_ch_slf36

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **126**
- After correlation prune: **86**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__atr_ratio_7_28` | 0.02246 | 0.0271 |
| 2 | `ma_cross_context__pos_in_m1` | 0.02136 | 0.0299 |
| 3 | `ma_geometry__body_to_range` | 0.01781 | 0.0723 |
| 4 | `ma_cross_context__adx_rank_200` | 0.01407 | 0.0000 |
| 5 | `ma_cross_context__dist_low_m1` | 0.01354 | 0.0347 |
| 6 | `ma_cross_context__adx_change_1` | 0.01290 | 0.0019 |
| 7 | `ma_cross_context__adx_fast_slow` | 0.00637 | 0.0300 |
| 8 | `ma_geometry__approach_gap` | 0.00521 | 0.0000 |
| 9 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00495 | 0.0220 |
| 10 | `ma_cross_context__rvol_ratio_10_50` | 0.00465 | 0.0000 |
| 11 | `ma_geometry_ext__ribbon_width` | 0.00410 | 0.0182 |
| 12 | `ma_geometry_ext__xlong_slope_20` | 0.00394 | 0.0212 |
| 13 | `ma_cross_context__expansion_age` | 0.00381 | 0.0411 |
| 14 | `ma_cross_context__squeeze_age` | 0.00319 | 0.1153 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_low_m1` | 2.94 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.25 ✅ |
| `ma_cross_context__adx_rank_200` | 2.06 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 2.06 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.91 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.74 ✅ |
| `ma_cross_context__pos_in_m1` | 1.73 ✅ |
| `ma_cross_context__adx_change_1` | 1.59 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.51 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 1.41 ✅ |
| `ma_cross_context__squeeze_age` | 1.29 ✅ |
| `ma_geometry__approach_gap` | 1.26 ✅ |
| `ma_cross_context__expansion_age` | 1.20 ✅ |
| `ma_geometry__body_to_range` | 1.15 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02246, top_mi=0.1153, max_vif=2.94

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

![joint_ma_cross_context_pos_in_m1](plots/joint_ma_cross_context_pos_in_m1.png)

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)
