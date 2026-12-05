# Feature Lab: t3_link_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.0, 'tp_mult': 3.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 40, 'kind': 'sma'}
**Pair:** `LINK/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__gap_high_w1_m1` | 0.01367 | 0.0538 |
| 2 | `ma_geometry__body_to_range` | 0.01174 | 0.0000 |
| 3 | `ma_cross_context__dist_low_w2` | 0.00985 | 0.0144 |
| 4 | `ma_cross_context__atr_change_10` | 0.00791 | 0.0411 |
| 5 | `ma_geometry__efficiency_20` | 0.00787 | 0.0253 |
| 6 | `ma_geometry__prev_state_len` | 0.00579 | 0.0195 |
| 7 | `ma_cross_context__pos_in_m1` | 0.00578 | 0.0273 |
| 8 | `ma_cross_context__cusum_bars_since_s` | 0.00462 | 0.0376 |
| 9 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00456 | 0.0179 |
| 10 | `ma_cross_context__cusum_net_f` | 0.00286 | 0.0043 |
| 11 | `ma_geometry_ext__ma_long_env_pos` | 0.00283 | 0.0168 |
| 12 | `ma_geometry__dist_z_50` | 0.00221 | 0.0092 |
| 13 | `ma_cross_context__cusum_fill_pos_s` | 0.00190 | 0.0190 |
| 14 | `ma_geometry__dist_min_20` | 0.00183 | 0.0025 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_m1` | 4.74 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 3.39 ✅ |
| `ma_geometry__dist_z_50` | 3.09 ✅ |
| `ma_geometry_ext__ma_long_env_pos` | 2.73 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 2.19 ✅ |
| `ma_cross_context__dist_low_w2` | 2.14 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 2.13 ✅ |
| `ma_geometry__dist_min_20` | 2.10 ✅ |
| `ma_cross_context__cusum_net_f` | 1.25 ✅ |
| `ma_geometry__efficiency_20` | 1.25 ✅ |
| `ma_cross_context__atr_change_10` | 1.21 ✅ |
| `ma_geometry__prev_state_len` | 1.19 ✅ |
| `ma_geometry__body_to_range` | 1.16 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01367, top_mi=0.0538, max_vif=4.74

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

![joint_ma_cross_context_gap_high_w1_m1](plots/joint_ma_cross_context_gap_high_w1_m1.png)

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)
