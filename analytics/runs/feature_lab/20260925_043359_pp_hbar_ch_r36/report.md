# Feature Lab: pp_hbar_ch_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **126**
- After correlation prune: **86**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_high_m1` | 0.02940 | 0.0204 |
| 2 | `ma_geometry__close_pos_in_bar` | 0.01864 | 0.0047 |
| 3 | `ma_cross_context__atr_ratio_7_28` | 0.01762 | 0.0243 |
| 4 | `ma_cross_context__parkinson_20` | 0.01144 | 0.1679 |
| 5 | `ma_geometry__body_to_range` | 0.01126 | 0.0709 |
| 6 | `ma_cross_context__bb_width_rank_200` | 0.00970 | 0.0446 |
| 7 | `ma_geometry__dist_lag1` | 0.00869 | 0.0000 |
| 8 | `ma_geometry__dist_z_50` | 0.00855 | 0.0628 |
| 9 | `ma_geometry__bar_range` | 0.00854 | 0.0000 |
| 10 | `ma_cross_context__cusum_fill_neg_s` | 0.00848 | 0.0358 |
| 11 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00642 | 0.0256 |
| 12 | `ma_geometry__dist_lag5` | 0.00625 | 0.0124 |
| 13 | `ma_geometry__body` | 0.00549 | 0.0000 |
| 14 | `ma_geometry_ext__slope_short_std_20` | 0.00499 | 0.0099 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag5` | 5.12 ⚠️ |
| `ma_geometry__dist_lag1` | 3.77 ✅ |
| `ma_geometry__dist_z_50` | 2.76 ✅ |
| `ma_geometry__body` | 2.64 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.44 ✅ |
| `ma_geometry__close_pos_in_bar` | 2.00 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.74 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.56 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.53 ✅ |
| `ma_geometry__bar_range` | 1.48 ✅ |
| `ma_cross_context__dist_high_m1` | 1.45 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.39 ✅ |
| `ma_cross_context__parkinson_20` | 1.31 ✅ |
| `ma_geometry__body_to_range` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02940, top_mi=0.1679, max_vif=5.12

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

![joint_ma_cross_context_atr_ratio_7_28](plots/joint_ma_cross_context_atr_ratio_7_28.png)

![joint_ma_cross_context_dist_high_m1](plots/joint_ma_cross_context_dist_high_m1.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)
