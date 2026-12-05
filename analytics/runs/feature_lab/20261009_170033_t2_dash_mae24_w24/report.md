# Feature Lab: t2_dash_mae24_w24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `DASH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__efficiency_20` | 0.03085 | 0.0418 |
| 2 | `ma_cross_context__cusum_fill_pos_f` | 0.01130 | 0.0156 |
| 3 | `ma_geometry_ext__curv_long_10` | 0.01034 | 0.0135 |
| 4 | `ma_cross_context__cusum_fill_neg_s` | 0.01026 | 0.0235 |
| 5 | `ma_cross_context__pos_in_m1` | 0.00992 | 0.0325 |
| 6 | `ma_geometry__close_pos_in_bar` | 0.00929 | 0.0000 |
| 7 | `ma_cross_context__cusum_fill_neg_f` | 0.00866 | 0.0292 |
| 8 | `ma_geometry_ext__px_vs_xlong` | 0.00679 | 0.0489 |
| 9 | `ma_cross_context__atr_change_10` | 0.00502 | 0.0802 |
| 10 | `ma_geometry__dist_lag5` | 0.00486 | 0.0000 |
| 11 | `ma_cross_context__di_plus` | 0.00435 | 0.0102 |
| 12 | `ma_cross_context__vol_x_adx` | 0.00424 | 0.0179 |
| 13 | `ma_cross_context__vol_rank_200` | 0.00291 | 0.0203 |
| 14 | `ma_geometry__slope_short_streak` | 0.00285 | 0.0042 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 4.44 ✅ |
| `ma_geometry__slope_short_streak` | 3.19 ✅ |
| `ma_geometry__dist_lag5` | 2.89 ✅ |
| `ma_geometry_ext__curv_long_10` | 2.73 ✅ |
| `ma_cross_context__pos_in_m1` | 2.34 ✅ |
| `ma_cross_context__vol_rank_200` | 2.26 ✅ |
| `ma_cross_context__di_plus` | 2.17 ✅ |
| `ma_cross_context__vol_x_adx` | 2.11 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.82 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.58 ✅ |
| `ma_cross_context__atr_change_10` | 1.44 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.37 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.29 ✅ |
| `ma_geometry__efficiency_20` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03085, top_mi=0.0802, max_vif=4.44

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

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)

![joint_ma_geometry_ext_curv_long_10](plots/joint_ma_geometry_ext_curv_long_10.png)
