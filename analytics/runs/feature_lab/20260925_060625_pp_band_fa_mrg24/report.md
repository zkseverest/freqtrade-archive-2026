# Feature Lab: pp_band_fa_mrg24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 1.5, 'mode': 'margin', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_low_w2` | 0.01533 | 0.0019 |
| 2 | `ma_geometry__slope_long_r2_20` | 0.01253 | 0.0502 |
| 3 | `ma_geometry_ext__ma_long_env_pos` | 0.00722 | 0.0103 |
| 4 | `ma_geometry__bar_range` | 0.00677 | 0.0355 |
| 5 | `ma_geometry__slope_agree` | 0.00462 | 0.0082 |
| 6 | `ma_cross_context__gap_high_w1_m1` | 0.00364 | 0.0059 |
| 7 | `ma_geometry_ext__mid_vs_long` | 0.00342 | 0.0154 |
| 8 | `ma_cross_context__dist_low_w1` | 0.00309 | 0.0027 |
| 9 | `ma_geometry__slope_short_10` | 0.00288 | 0.0240 |
| 10 | `ma_cross_context__pos_in_w1` | 0.00286 | 0.0142 |
| 11 | `ma_cross_context__gap_low_w1_m1` | 0.00218 | 0.0062 |
| 12 | `ma_geometry_ext__ribbon_order` | 0.00171 | 0.0090 |
| 13 | `ma_cross_context__cusum_fill_pos_f` | 0.00158 | 0.0101 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w1` | 5.12 ⚠️ |
| `ma_cross_context__dist_low_w1` | 3.39 ✅ |
| `ma_cross_context__dist_low_w2` | 2.94 ✅ |
| `ma_geometry_ext__ma_long_env_pos` | 2.67 ✅ |
| `ma_geometry_ext__ribbon_order` | 2.20 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.60 ✅ |
| `ma_geometry__slope_short_10` | 1.24 ✅ |
| `ma_geometry_ext__mid_vs_long` | 1.20 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.18 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.07 ✅ |
| `ma_geometry__bar_range` | 1.05 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.03 ✅ |
| `ma_geometry__slope_agree` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01533, top_mi=0.0502, max_vif=5.12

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

![joint_ma_geometry_ext_ma_long_env_pos](plots/joint_ma_geometry_ext_ma_long_env_pos.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
