# Feature Lab: t2_aave_mae18

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `AAVE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **92**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__di_plus` | 0.00900 | 0.0153 |
| 2 | `ma_cross_context__dist_low_w2` | 0.00756 | 0.0393 |
| 3 | `ma_cross_context__vol_rank_200` | 0.00701 | 0.0914 |
| 4 | `ma_geometry__slope_short_r2_10` | 0.00387 | 0.0410 |
| 5 | `ma_cross_context__cusum_net_s` | 0.00384 | 0.0350 |
| 6 | `ma_cross_context__dist_high_w2` | 0.00378 | 0.0604 |
| 7 | `ma_geometry__approach_gap` | 0.00256 | 0.0000 |
| 8 | `ma_cross_context__parkinson_20` | 0.00120 | 0.0488 |
| 9 | `ma_geometry__dist_min_20` | 0.00076 | 0.0263 |
| 10 | `ma_cross_context__cusum_align_f_s` | 0.00073 | 0.0222 |
| 11 | `ma_geometry__slope_long_5` | 0.00060 | 0.0000 |
| 12 | `ma_cross_context__dist_low_w1` | 0.00053 | 0.0120 |
| 13 | `ma_cross_context__cusum_flips_96` | 0.00023 | 0.0175 |
| 14 | `ma_cross_context__gap_high_w1_m1` | 0.00009 | 0.0014 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_5` | 3.82 ✅ |
| `ma_geometry__dist_min_20` | 3.69 ✅ |
| `ma_cross_context__dist_low_w1` | 2.32 ✅ |
| `ma_cross_context__dist_high_w2` | 2.28 ✅ |
| `ma_cross_context__dist_low_w2` | 1.79 ✅ |
| `ma_cross_context__di_plus` | 1.75 ✅ |
| `ma_cross_context__vol_rank_200` | 1.73 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.63 ✅ |
| `ma_cross_context__parkinson_20` | 1.55 ✅ |
| `ma_cross_context__cusum_net_s` | 1.42 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.20 ✅ |
| `ma_geometry__approach_gap` | 1.12 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.12 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00900, top_mi=0.0914, max_vif=3.82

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

![joint_ma_cross_context_di_plus](plots/joint_ma_cross_context_di_plus.png)

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
