# Feature Lab: pp_band_ch_mrg24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.0, 'mode': 'margin', 'tp_mult': 5.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__dist_low_w2` | 0.01281 | 0.0059 |
| 2 | `ma_geometry__slope_long_r2_20` | 0.01242 | 0.0481 |
| 3 | `ma_cross_context__dist_high_w1` | 0.00671 | 0.0052 |
| 4 | `ma_cross_context__pos_in_w1` | 0.00487 | 0.0128 |
| 5 | `ma_geometry__bar_range` | 0.00478 | 0.0389 |
| 6 | `ma_geometry_ext__mid_vs_long` | 0.00469 | 0.0114 |
| 7 | `ma_geometry_ext__ma_long_env_pos` | 0.00449 | 0.0153 |
| 8 | `ma_geometry__slope_agree` | 0.00357 | 0.0076 |
| 9 | `ma_geometry__slope_short_10` | 0.00330 | 0.0234 |
| 10 | `ma_cross_context__cusum_fill_pos_f` | 0.00244 | 0.0123 |
| 11 | `ma_cross_context__bb_width_rank_200` | 0.00193 | 0.0097 |
| 12 | `ma_geometry__slope_long_20` | 0.00173 | 0.0000 |
| 13 | `ma_geometry__dist_pct_rank_200` | 0.00085 | 0.0238 |
| 14 | `ma_cross_context__dist_high_w2` | 0.00052 | 0.0138 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w1` | 6.46 ⚠️ |
| `ma_cross_context__dist_high_w1` | 3.66 ✅ |
| `ma_geometry_ext__ma_long_env_pos` | 3.55 ✅ |
| `ma_geometry__slope_long_20` | 3.53 ✅ |
| `ma_cross_context__dist_high_w2` | 1.93 ✅ |
| `ma_cross_context__dist_low_w2` | 1.77 ✅ |
| `ma_geometry__slope_short_10` | 1.36 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.34 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.34 ✅ |
| `ma_geometry_ext__mid_vs_long` | 1.24 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.18 ✅ |
| `ma_geometry__bar_range` | 1.10 ✅ |
| `ma_geometry__slope_agree` | 1.07 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01281, top_mi=0.0481, max_vif=6.46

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

![joint_ma_cross_context_dist_high_w1](plots/joint_ma_cross_context_dist_high_w1.png)

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
