# Feature Lab: pp_iota_ch_mae4

**Target:** `ma_cross_quality` {'horizon': 4, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 20, 'long': 100, 'kind': 'wma'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.03412 | 0.1056 |
| 2 | `ma_cross_context__parkinson_20` | 0.03266 | 0.0384 |
| 3 | `ma_geometry__approach_gap` | 0.02009 | 0.0848 |
| 4 | `ma_geometry_ext__bars_to_cross_est` | 0.01799 | 0.0108 |
| 5 | `ma_geometry__lower_wick` | 0.01731 | 0.0591 |
| 6 | `ma_cross_context__adx_rank_200` | 0.01415 | 0.0420 |
| 7 | `ma_geometry_ext__dist_reg_r2_10` | 0.01247 | 0.0182 |
| 8 | `ma_cross_context__gap_high_w1_m1` | 0.01169 | 0.0111 |
| 9 | `ma_cross_context__atr_ratio_7_28` | 0.00830 | 0.0505 |
| 10 | `ma_geometry__efficiency_20` | 0.00572 | 0.0416 |
| 11 | `ma_geometry_ext__px_above_short_frac_20` | 0.00485 | 0.0366 |
| 12 | `ma_cross_context__adx_slope_5` | 0.00421 | 0.0020 |
| 13 | `ma_cross_context__adx_28` | 0.00358 | 0.0444 |
| 14 | `ma_geometry__slope_long_3` | 0.00323 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__approach_gap` | 4.35 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 2.96 ✅ |
| `ma_geometry__efficiency_20` | 2.30 ✅ |
| `ma_cross_context__vol_rank_200` | 2.23 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.75 ✅ |
| `ma_cross_context__adx_rank_200` | 1.60 ✅ |
| `ma_cross_context__adx_28` | 1.60 ✅ |
| `ma_cross_context__adx_slope_5` | 1.57 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.49 ✅ |
| `ma_cross_context__parkinson_20` | 1.48 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.36 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.23 ✅ |
| `ma_geometry__slope_long_3` | 1.21 ✅ |
| `ma_geometry__lower_wick` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03412, top_mi=0.1056, max_vif=4.35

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_approach_gap](plots/joint_ma_geometry_approach_gap.png)
