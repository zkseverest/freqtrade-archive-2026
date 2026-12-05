# Feature Lab: pp_iota_fa_mae8

**Target:** `ma_cross_quality` {'horizon': 8, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.02039 | 0.0557 |
| 2 | `ma_geometry__efficiency_20` | 0.01219 | 0.0189 |
| 3 | `ma_geometry__dist_min_20` | 0.00822 | 0.0108 |
| 4 | `ma_geometry__body` | 0.00794 | 0.0000 |
| 5 | `ma_cross_context__range_m1_over_w1` | 0.00641 | 0.0122 |
| 6 | `ma_cross_context__pos_in_w1` | 0.00562 | 0.0206 |
| 7 | `ma_geometry__dist` | 0.00506 | 0.0000 |
| 8 | `ma_cross_context__pos_in_m1` | 0.00430 | 0.0022 |
| 9 | `ma_geometry_ext__px_above_short_frac_20` | 0.00423 | 0.0259 |
| 10 | `ma_cross_context__rvol_ratio_10_50` | 0.00415 | 0.0181 |
| 11 | `ma_geometry_ext__dist_curv_10` | 0.00388 | 0.0186 |
| 12 | `ma_cross_context__parkinson_20` | 0.00379 | 0.0288 |
| 13 | `ma_cross_context__cusum_align_f_s` | 0.00230 | 0.0149 |
| 14 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00182 | 0.0045 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist` | 2.67 ✅ |
| `ma_cross_context__pos_in_w1` | 2.65 ✅ |
| `ma_geometry_ext__dist_curv_10` | 2.48 ✅ |
| `ma_geometry__dist_min_20` | 2.06 ✅ |
| `ma_cross_context__vol_rank_200` | 1.93 ✅ |
| `ma_geometry__body` | 1.66 ✅ |
| `ma_cross_context__pos_in_m1` | 1.61 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.47 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.42 ✅ |
| `ma_cross_context__parkinson_20` | 1.38 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.18 ✅ |
| `ma_geometry__efficiency_20` | 1.06 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.03 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02039, top_mi=0.0557, max_vif=2.67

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

![joint_ma_geometry_dist_min_20](plots/joint_ma_geometry_dist_min_20.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)
