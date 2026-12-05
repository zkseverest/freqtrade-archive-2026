# Feature Lab: pp_iota_fa_fe24

**Target:** `ma_cross_path` {'horizon': 24, 'mode': 'fwd_eff', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__pos_in_m1` | 0.01029 | 0.0155 |
| 2 | `ma_cross_context__cusum_bars_since_s` | 0.00961 | 0.0143 |
| 3 | `ma_geometry_ext__ribbon_width` | 0.00705 | 0.0074 |
| 4 | `ma_geometry__approach_gap` | 0.00617 | 0.0171 |
| 5 | `ma_cross_context__dist_high_m1` | 0.00508 | 0.0631 |
| 6 | `ma_geometry_ext__xlong_slope_20` | 0.00505 | 0.0005 |
| 7 | `ma_geometry_ext__dist_reg_slope_10` | 0.00491 | 0.0504 |
| 8 | `ma_geometry__dist_std_20` | 0.00490 | 0.0178 |
| 9 | `ma_cross_context__natr_14` | 0.00486 | 0.0186 |
| 10 | `ma_cross_context__cusum_align_f_s` | 0.00442 | 0.0350 |
| 11 | `ma_geometry__prev_state_len` | 0.00379 | 0.0276 |
| 12 | `ma_geometry__slope_long_20` | 0.00320 | 0.0065 |
| 13 | `ma_cross_context__cusum_bars_since_f` | 0.00255 | 0.0155 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_20` | 6.67 ⚠️ |
| `ma_geometry_ext__dist_reg_slope_10` | 3.78 ✅ |
| `ma_cross_context__pos_in_m1` | 3.78 ✅ |
| `ma_cross_context__dist_high_m1` | 3.46 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 3.10 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.94 ✅ |
| `ma_geometry__dist_std_20` | 1.73 ✅ |
| `ma_geometry__prev_state_len` | 1.30 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.26 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.22 ✅ |
| `ma_geometry__approach_gap` | 1.15 ✅ |
| `ma_cross_context__natr_14` | 1.12 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01029, top_mi=0.0631, max_vif=6.67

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

![joint_ma_cross_context_cusum_bars_since_s](plots/joint_ma_cross_context_cusum_bars_since_s.png)

![joint_ma_cross_context_pos_in_m1](plots/joint_ma_cross_context_pos_in_m1.png)

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)
