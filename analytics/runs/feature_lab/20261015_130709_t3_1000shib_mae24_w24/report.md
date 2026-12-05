# Feature Lab: t3_1000shib_mae24_w24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'sma'}
**Pair:** `1000SHIB/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **97**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__efficiency_20` | 0.02050 | 0.0000 |
| 2 | `ma_cross_context__vol_rank_200` | 0.01386 | 0.0389 |
| 3 | `ma_cross_context__cusum_align_f_s` | 0.00972 | 0.0039 |
| 4 | `ma_geometry_ext__ribbon_width` | 0.00814 | 0.0278 |
| 5 | `ma_cross_context__dist_high_w2` | 0.00801 | 0.0088 |
| 6 | `ma_geometry_ext__atr_vs_dist` | 0.00647 | 0.0140 |
| 7 | `ma_geometry_ext__curv_long_10` | 0.00619 | 0.0077 |
| 8 | `ma_geometry__upper_wick` | 0.00578 | 0.0000 |
| 9 | `ma_geometry__bar_range` | 0.00473 | 0.0000 |
| 10 | `ma_geometry__dist_min_20` | 0.00457 | 0.0000 |
| 11 | `ma_cross_context__gap_low_w1_m1` | 0.00442 | 0.0101 |
| 12 | `ma_geometry__lower_wick` | 0.00439 | 0.0000 |
| 13 | `ma_geometry_ext__curv_short_5` | 0.00431 | 0.0441 |
| 14 | `ma_geometry__slope_short_r2_10` | 0.00391 | 0.0025 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__bar_range` | 2.01 ✅ |
| `ma_geometry__dist_min_20` | 1.76 ✅ |
| `ma_geometry__lower_wick` | 1.57 ✅ |
| `ma_cross_context__dist_high_w2` | 1.55 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.45 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.43 ✅ |
| `ma_geometry__upper_wick` | 1.35 ✅ |
| `ma_cross_context__vol_rank_200` | 1.32 ✅ |
| `ma_geometry__efficiency_20` | 1.28 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.24 ✅ |
| `ma_geometry_ext__curv_short_5` | 1.19 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.12 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.11 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02050, top_mi=0.0441, max_vif=2.01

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

![joint_ma_cross_context_cusum_align_f_s](plots/joint_ma_cross_context_cusum_align_f_s.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)
