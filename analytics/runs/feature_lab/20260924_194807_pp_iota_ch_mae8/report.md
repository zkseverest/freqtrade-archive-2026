# Feature Lab: pp_iota_ch_mae8

**Target:** `ma_cross_quality` {'horizon': 8, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 20, 'long': 100, 'kind': 'wma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__vol_rank_200` | 0.06446 | 0.1092 |
| 2 | `ma_geometry__approach_gap` | 0.03231 | 0.0158 |
| 3 | `ma_geometry__close_pos_in_bar` | 0.01280 | 0.0399 |
| 4 | `ma_cross_context__parkinson_20` | 0.01137 | 0.0132 |
| 5 | `ma_geometry__dist_z_50` | 0.00784 | 0.0148 |
| 6 | `ma_cross_context__di_minus` | 0.00741 | 0.0307 |
| 7 | `ma_geometry__prev_state_len` | 0.00687 | 0.0263 |
| 8 | `ma_cross_context__atr_ratio_7_28` | 0.00614 | 0.0101 |
| 9 | `ma_geometry__slope_short_streak` | 0.00586 | 0.0000 |
| 10 | `ma_geometry__slope_long_3` | 0.00568 | 0.0000 |
| 11 | `ma_geometry__slope_long_r2_20` | 0.00475 | 0.0000 |
| 12 | `ma_cross_context__squeeze_age` | 0.00465 | 0.0142 |
| 13 | `ma_geometry_ext__xlong_slope_20` | 0.00355 | 0.0000 |
| 14 | `ma_geometry__bar_range` | 0.00328 | 0.0189 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__di_minus` | 4.03 ✅ |
| `ma_geometry__dist_z_50` | 3.46 ✅ |
| `ma_geometry__slope_long_3` | 2.74 ✅ |
| `ma_geometry__slope_short_streak` | 2.56 ✅ |
| `ma_cross_context__vol_rank_200` | 2.02 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 1.90 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.51 ✅ |
| `ma_cross_context__parkinson_20` | 1.45 ✅ |
| `ma_geometry__bar_range` | 1.28 ✅ |
| `ma_geometry__prev_state_len` | 1.28 ✅ |
| `ma_cross_context__squeeze_age` | 1.23 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.23 ✅ |
| `ma_geometry__approach_gap` | 1.23 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.06446, top_mi=0.1092, max_vif=4.03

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_approach_gap](plots/joint_ma_geometry_approach_gap.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)
