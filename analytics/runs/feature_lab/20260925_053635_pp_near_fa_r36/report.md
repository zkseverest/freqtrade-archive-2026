# Feature Lab: pp_near_fa_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **97**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry_ext__px_above_short_frac_20` | 0.01032 | 0.0769 |
| 2 | `ma_geometry__bar_range` | 0.00939 | 0.0065 |
| 3 | `ma_cross_context__dist_high_w2` | 0.00888 | 0.0272 |
| 4 | `ma_cross_context__parkinson_20` | 0.00847 | 0.7660 |
| 5 | `ma_cross_context__pos_in_m1` | 0.00651 | 0.0470 |
| 6 | `ma_cross_context__dist_high_w1` | 0.00521 | 0.0274 |
| 7 | `ma_cross_context__adx_slope_5` | 0.00358 | 0.0067 |
| 8 | `ma_cross_context__cusum_net_s` | 0.00274 | 0.0254 |
| 9 | `ma_cross_context__bars_since_low_w1` | 0.00247 | 0.0386 |
| 10 | `ma_cross_context__dist_high_m1` | 0.00246 | 0.0378 |
| 11 | `ma_geometry__prev_state_len` | 0.00212 | 0.0090 |
| 12 | `ma_cross_context__cusum_fill_pos_s` | 0.00197 | 0.0158 |
| 13 | `ma_cross_context__range_w1` | 0.00181 | 0.0107 |
| 14 | `ma_cross_context__adx_change_1` | 0.00177 | 0.0242 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_net_s` | 5.55 ⚠️ |
| `ma_cross_context__cusum_fill_pos_s` | 5.38 ⚠️ |
| `ma_cross_context__dist_high_w1` | 5.24 ⚠️ |
| `ma_cross_context__pos_in_m1` | 4.43 ✅ |
| `ma_cross_context__dist_high_m1` | 4.30 ✅ |
| `ma_cross_context__range_w1` | 3.26 ✅ |
| `ma_cross_context__dist_high_w2` | 3.12 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.97 ✅ |
| `ma_cross_context__adx_change_1` | 1.53 ✅ |
| `ma_cross_context__adx_slope_5` | 1.33 ✅ |
| `ma_geometry__prev_state_len` | 1.25 ✅ |
| `ma_geometry__bar_range` | 1.21 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.17 ✅ |
| `ma_cross_context__parkinson_20` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01032, top_mi=0.7660, max_vif=5.55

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

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_ext_px_above_short_frac_20](plots/joint_ma_geometry_ext_px_above_short_frac_20.png)
