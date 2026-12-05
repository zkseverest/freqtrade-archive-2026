# Feature Lab: pp_iota_ch_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 20, 'long': 100, 'kind': 'wma'}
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
| 1 | `ma_geometry__slope_long_3` | 0.01796 | 0.0068 |
| 2 | `ma_geometry__dist_pct_rank_200` | 0.01660 | 0.0000 |
| 3 | `ma_geometry__approach_gap` | 0.01626 | 0.0270 |
| 4 | `ma_cross_context__vol_rank_200` | 0.01332 | 0.0963 |
| 5 | `ma_geometry__dist_lag1` | 0.01278 | 0.0480 |
| 6 | `ma_cross_context__dist_low_m1` | 0.00918 | 0.1023 |
| 7 | `ma_cross_context__atr_change_10` | 0.00815 | 0.0060 |
| 8 | `ma_cross_context__cusum_flips_96` | 0.00794 | 0.0553 |
| 9 | `ma_cross_context__adx_change_1` | 0.00779 | 0.0339 |
| 10 | `ma_cross_context__di_minus` | 0.00773 | 0.0563 |
| 11 | `ma_cross_context__range_m1_over_w1` | 0.00570 | 0.0020 |
| 12 | `ma_cross_context__atr_ratio_7_28` | 0.00496 | 0.0207 |
| 13 | `ma_cross_context__dist_high_w1` | 0.00446 | 0.0009 |
| 14 | `ma_cross_context__adx_slope_5` | 0.00351 | 0.0002 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__atr_change_10` | 3.98 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 3.77 ✅ |
| `ma_cross_context__di_minus` | 3.76 ✅ |
| `ma_cross_context__adx_change_1` | 2.92 ✅ |
| `ma_cross_context__dist_high_w1` | 2.88 ✅ |
| `ma_geometry__dist_lag1` | 2.79 ✅ |
| `ma_cross_context__adx_slope_5` | 2.52 ✅ |
| `ma_geometry__slope_long_3` | 2.33 ✅ |
| `ma_cross_context__dist_low_m1` | 1.88 ✅ |
| `ma_cross_context__vol_rank_200` | 1.83 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.63 ✅ |
| `ma_geometry__approach_gap` | 1.35 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.23 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01796, top_mi=0.1023, max_vif=3.98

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

![joint_ma_geometry_approach_gap](plots/joint_ma_geometry_approach_gap.png)

![joint_ma_geometry_dist_pct_rank_200](plots/joint_ma_geometry_dist_pct_rank_200.png)

![joint_ma_geometry_slope_long_3](plots/joint_ma_geometry_slope_long_3.png)
