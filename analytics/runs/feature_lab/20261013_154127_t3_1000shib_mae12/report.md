# Feature Lab: t3_1000shib_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'sma'}
**Pair:** `1000SHIB/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__upper_wick` | 0.02675 | 0.0111 |
| 2 | `ma_cross_context__parkinson_20` | 0.02312 | 0.0710 |
| 3 | `ma_cross_context__vol_x_adx` | 0.01334 | 0.0072 |
| 4 | `ma_geometry__dist_min_20` | 0.01162 | 0.0189 |
| 5 | `ma_cross_context__dist_high_w2` | 0.00991 | 0.0227 |
| 6 | `ma_cross_context__di_minus` | 0.00806 | 0.0071 |
| 7 | `ma_geometry_ext__dist_curv_10` | 0.00789 | 0.0040 |
| 8 | `ma_cross_context__bb_width_rank_200` | 0.00754 | 0.0462 |
| 9 | `ma_geometry__slope_long_20` | 0.00575 | 0.0000 |
| 10 | `ma_cross_context__cusum_fill_pos_s` | 0.00570 | 0.0060 |
| 11 | `ma_cross_context__gap_high_w1_m1` | 0.00432 | 0.0358 |
| 12 | `ma_cross_context__cusum_flips_96` | 0.00425 | 0.0143 |
| 13 | `ma_cross_context__vol_rank_200` | 0.00334 | 0.0620 |
| 14 | `ma_geometry__dist_lag1` | 0.00204 | 0.0503 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_20` | 5.03 ⚠️ |
| `ma_geometry__dist_min_20` | 4.80 ✅ |
| `ma_cross_context__vol_rank_200` | 4.14 ✅ |
| `ma_cross_context__bb_width_rank_200` | 3.19 ✅ |
| `ma_geometry__dist_lag1` | 3.03 ✅ |
| `ma_geometry_ext__dist_curv_10` | 2.71 ✅ |
| `ma_cross_context__vol_x_adx` | 2.57 ✅ |
| `ma_cross_context__dist_high_w2` | 1.97 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.83 ✅ |
| `ma_cross_context__di_minus` | 1.77 ✅ |
| `ma_cross_context__parkinson_20` | 1.55 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.45 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.26 ✅ |
| `ma_geometry__upper_wick` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02675, top_mi=0.0710, max_vif=5.03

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

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
