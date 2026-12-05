# Feature Lab: pp_iota_fa_rp24

**Target:** `ma_cross_path` {'horizon': 24, 'mode': 'regime_persist', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry_ext__px_vs_mid` | 0.01695 | 0.0334 |
| 2 | `ma_cross_context__cusum_fill_pos_f` | 0.00823 | 0.0375 |
| 3 | `ma_cross_context__cusum_fill_pos_s` | 0.00788 | 0.0453 |
| 4 | `ma_geometry__dist` | 0.00698 | 0.0016 |
| 5 | `ma_cross_context__di_minus` | 0.00521 | 0.0110 |
| 6 | `ma_geometry__dist_lag5` | 0.00455 | 0.0000 |
| 7 | `ma_geometry__close_pos_in_bar` | 0.00451 | 0.0108 |
| 8 | `ma_cross_context__pos_in_m1` | 0.00402 | 0.0456 |
| 9 | `ma_geometry__bar_range` | 0.00333 | 0.0350 |
| 10 | `ma_cross_context__dist_high_m1` | 0.00273 | 0.0091 |
| 11 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00245 | 0.0190 |
| 12 | `ma_cross_context__cusum_bars_since_s` | 0.00213 | 0.0532 |
| 13 | `ma_cross_context__adx_28` | 0.00204 | 0.0049 |
| 14 | `ma_cross_context__cusum_dir_agree` | 0.00200 | 0.0388 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 7.17 ⚠️ |
| `ma_cross_context__pos_in_m1` | 3.81 ✅ |
| `ma_cross_context__dist_high_m1` | 3.49 ✅ |
| `ma_geometry__dist` | 3.25 ✅ |
| `ma_geometry__dist_lag5` | 2.58 ✅ |
| `ma_cross_context__di_minus` | 2.49 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 2.30 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.77 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.58 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.40 ✅ |
| `ma_geometry__bar_range` | 1.27 ✅ |
| `ma_cross_context__adx_28` | 1.21 ✅ |
| `ma_cross_context__cusum_dir_agree` | 1.18 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01695, top_mi=0.0532, max_vif=7.17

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

![joint_ma_cross_context_cusum_fill_pos_f](plots/joint_ma_cross_context_cusum_fill_pos_f.png)

![joint_ma_cross_context_cusum_fill_pos_s](plots/joint_ma_cross_context_cusum_fill_pos_s.png)

![joint_ma_geometry_ext_px_vs_mid](plots/joint_ma_geometry_ext_px_vs_mid.png)
