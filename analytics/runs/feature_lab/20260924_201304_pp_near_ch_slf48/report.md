# Feature Lab: pp_near_ch_slf48

**Target:** `ma_cross_stop_survival` {'horizon': 48, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__close_pos_in_bar` | 0.03166 | 0.0000 |
| 2 | `ma_geometry__bar_range` | 0.01399 | 0.0158 |
| 3 | `ma_cross_context__dist_low_w2` | 0.01354 | 0.0442 |
| 4 | `ma_geometry__dist_max_20` | 0.01055 | 0.0000 |
| 5 | `ma_geometry_ext__slope_rank_short_100` | 0.01044 | 0.0139 |
| 6 | `ma_cross_context__vol_x_adx` | 0.00777 | 0.0562 |
| 7 | `ma_cross_context__cusum_fill_pos_f` | 0.00597 | 0.0152 |
| 8 | `ma_geometry__approach_gap` | 0.00465 | 0.0129 |
| 9 | `ma_cross_context__dist_high_w1` | 0.00313 | 0.0145 |
| 10 | `ma_geometry__body_to_range` | 0.00216 | 0.0223 |
| 11 | `ma_geometry__dist_lag5` | 0.00183 | 0.0260 |
| 12 | `ma_cross_context__cusum_dir_agree` | 0.00136 | 0.0058 |
| 13 | `ma_cross_context__cusum_bars_since_f` | 0.00132 | 0.0099 |
| 14 | `ma_cross_context__adx_slope_5` | 0.00131 | 0.0293 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__slope_rank_short_100` | 6.46 ⚠️ |
| `ma_geometry__dist_lag5` | 5.31 ⚠️ |
| `ma_cross_context__cusum_bars_since_f` | 2.32 ✅ |
| `ma_geometry__dist_max_20` | 2.11 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.93 ✅ |
| `ma_cross_context__dist_high_w1` | 1.77 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.69 ✅ |
| `ma_geometry__bar_range` | 1.55 ✅ |
| `ma_cross_context__dist_low_w2` | 1.43 ✅ |
| `ma_geometry__approach_gap` | 1.39 ✅ |
| `ma_cross_context__cusum_dir_agree` | 1.35 ✅ |
| `ma_geometry__body_to_range` | 1.31 ✅ |
| `ma_cross_context__vol_x_adx` | 1.26 ✅ |
| `ma_cross_context__adx_slope_5` | 1.23 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03166, top_mi=0.0562, max_vif=6.46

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

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)
