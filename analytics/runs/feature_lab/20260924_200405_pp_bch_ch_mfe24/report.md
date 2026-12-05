# Feature Lab: pp_bch_ch_mfe24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__bb_width_20` | 0.05124 | 0.0492 |
| 2 | `ma_geometry__dist_lag3` | 0.01602 | 0.0199 |
| 3 | `ma_geometry__bar_range` | 0.01067 | 0.0083 |
| 4 | `ma_cross_context__dist_low_w2` | 0.00923 | 0.0124 |
| 5 | `ma_cross_context__dist_high_w1` | 0.00465 | 0.0273 |
| 6 | `ma_geometry_ext__curv_long_10` | 0.00409 | 0.0274 |
| 7 | `ma_cross_context__gap_low_w1_m1` | 0.00393 | 0.0206 |
| 8 | `ma_geometry__slope_long_10` | 0.00375 | 0.0165 |
| 9 | `ma_geometry__bar_above_long` | 0.00367 | 0.0000 |
| 10 | `ma_cross_context__adx_28` | 0.00233 | 0.0137 |
| 11 | `ma_cross_context__vol_rank_200` | 0.00167 | 0.0085 |
| 12 | `ma_geometry__dist_lag1` | 0.00136 | 0.0184 |
| 13 | `ma_geometry__dist_z_50` | 0.00094 | 0.0133 |
| 14 | `ma_cross_context__cusum_dir_agree` | 0.00084 | 0.0227 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag3` | 8.85 ⚠️ |
| `ma_geometry__slope_long_10` | 3.84 ✅ |
| `ma_geometry__bar_above_long` | 3.13 ✅ |
| `ma_geometry__dist_lag1` | 2.92 ✅ |
| `ma_geometry_ext__curv_long_10` | 2.55 ✅ |
| `ma_geometry__dist_z_50` | 2.46 ✅ |
| `ma_cross_context__dist_high_w1` | 2.39 ✅ |
| `ma_cross_context__vol_rank_200` | 1.90 ✅ |
| `ma_cross_context__dist_low_w2` | 1.84 ✅ |
| `ma_cross_context__adx_28` | 1.78 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.49 ✅ |
| `ma_cross_context__bb_width_20` | 1.42 ✅ |
| `ma_cross_context__cusum_dir_agree` | 1.21 ✅ |
| `ma_geometry__bar_range` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.05124, top_mi=0.0492, max_vif=8.85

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_dist_lag3](plots/joint_ma_geometry_dist_lag3.png)
