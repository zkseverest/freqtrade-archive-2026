# Feature Lab: pp_iota_ch_mae6_w24

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 20, 'long': 100, 'kind': 'wma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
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
| 1 | `ma_geometry_ext__slope_short_std_20` | 0.06492 | 0.0000 |
| 2 | `ma_cross_context__gap_low_w1_m1` | 0.02101 | 0.0409 |
| 3 | `ma_geometry_ext__dist_reg_r2_10` | 0.01335 | 0.0000 |
| 4 | `ma_cross_context__range_w1` | 0.01308 | 0.0215 |
| 5 | `ma_geometry__slope_long_20` | 0.01257 | 0.0074 |
| 6 | `ma_cross_context__cusum_align_f_s` | 0.00826 | 0.0255 |
| 7 | `ma_cross_context__dist_high_w2` | 0.00740 | 0.0563 |
| 8 | `ma_cross_context__atr_ratio_7_28` | 0.00709 | 0.0227 |
| 9 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00696 | 0.0314 |
| 10 | `ma_geometry__efficiency_20` | 0.00620 | 0.0269 |
| 11 | `ma_geometry__body_to_range` | 0.00548 | 0.0000 |
| 12 | `ma_geometry__dist` | 0.00466 | 0.0000 |
| 13 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00388 | 0.0157 |
| 14 | `ma_geometry_ext__ribbon_width` | 0.00274 | 0.0402 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__bars_since_px_cross_short` | 3.54 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 2.96 ✅ |
| `ma_geometry__slope_long_20` | 2.79 ✅ |
| `ma_geometry__dist` | 1.90 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.81 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.74 ✅ |
| `ma_cross_context__dist_high_w2` | 1.73 ✅ |
| `ma_geometry__efficiency_20` | 1.65 ✅ |
| `ma_cross_context__range_w1` | 1.59 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.50 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.48 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.41 ✅ |
| `ma_geometry__body_to_range` | 1.06 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.06492, top_mi=0.0563, max_vif=3.54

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

![joint_ma_cross_context_gap_low_w1_m1](plots/joint_ma_cross_context_gap_low_w1_m1.png)

![joint_ma_geometry_ext_dist_reg_r2_10](plots/joint_ma_geometry_ext_dist_reg_r2_10.png)

![joint_ma_geometry_ext_slope_short_std_20](plots/joint_ma_geometry_ext_slope_short_std_20.png)
