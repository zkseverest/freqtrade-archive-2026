# Feature Lab: pp_band_ch_rp24

**Target:** `ma_cross_path` {'horizon': 24, 'mode': 'regime_persist', 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_geometry_ext__px_vs_mid` | 0.01555 | 0.0385 |
| 2 | `ma_geometry__bar_above_long` | 0.01284 | 0.0547 |
| 3 | `ma_geometry__bar_range` | 0.00955 | 0.0064 |
| 4 | `ma_geometry__body_to_range` | 0.00752 | 0.0339 |
| 5 | `ma_cross_context__bb_width_20` | 0.00499 | 0.0539 |
| 6 | `ma_cross_context__cusum_dir_agree` | 0.00407 | 0.0027 |
| 7 | `ma_geometry__efficiency_20` | 0.00396 | 0.0389 |
| 8 | `ma_cross_context__cusum_fill_pos_s` | 0.00387 | 0.0433 |
| 9 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00387 | 0.0148 |
| 10 | `ma_geometry_ext__atr_vs_dist` | 0.00348 | 0.0465 |
| 11 | `ma_geometry_ext__px_above_long_frac_50` | 0.00332 | 0.0237 |
| 12 | `ma_geometry_ext__slope_rank_short_100` | 0.00303 | 0.0446 |
| 13 | `ma_geometry__dist_z_50` | 0.00290 | 0.0063 |
| 14 | `ma_cross_context__gap_low_w1_m1` | 0.00212 | 0.0027 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_z_50` | 8.72 ⚠️ |
| `ma_geometry_ext__px_above_long_frac_50` | 6.93 ⚠️ |
| `ma_geometry_ext__px_vs_mid` | 5.01 ⚠️ |
| `ma_geometry_ext__slope_rank_short_100` | 4.48 ✅ |
| `ma_geometry__bar_above_long` | 4.31 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.90 ✅ |
| `ma_geometry__bar_range` | 1.28 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.23 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.20 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.20 ✅ |
| `ma_geometry__body_to_range` | 1.16 ✅ |
| `ma_cross_context__bb_width_20` | 1.16 ✅ |
| `ma_cross_context__cusum_dir_agree` | 1.12 ✅ |
| `ma_geometry__efficiency_20` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01555, top_mi=0.0547, max_vif=8.72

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

![joint_ma_geometry_bar_above_long](plots/joint_ma_geometry_bar_above_long.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_ext_px_vs_mid](plots/joint_ma_geometry_ext_px_vs_mid.png)
