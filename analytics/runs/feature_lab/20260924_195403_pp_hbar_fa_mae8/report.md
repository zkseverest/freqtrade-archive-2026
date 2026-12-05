# Feature Lab: pp_hbar_fa_mae8

**Target:** `ma_cross_quality` {'horizon': 8, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__atr_ratio_7_28` | 0.01390 | 0.0096 |
| 2 | `ma_cross_context__parkinson_20` | 0.00866 | 0.0123 |
| 3 | `ma_cross_context__di_minus` | 0.00760 | 0.0155 |
| 4 | `ma_cross_context__squeeze_age` | 0.00745 | 0.0337 |
| 5 | `ma_cross_context__cusum_net_s` | 0.00698 | 0.0025 |
| 6 | `ma_cross_context__gap_low_w1_m1` | 0.00577 | 0.0269 |
| 7 | `ma_geometry__slope_short_r2_10` | 0.00540 | 0.0038 |
| 8 | `ma_cross_context__dist_low_w2` | 0.00456 | 0.0126 |
| 9 | `ma_geometry_ext__xlong_slope_20` | 0.00450 | 0.0102 |
| 10 | `ma_geometry__lower_wick` | 0.00392 | 0.0135 |
| 11 | `ma_geometry_ext__dist_reg_r2_10` | 0.00371 | 0.0109 |
| 12 | `ma_cross_context__bars_since_low_w1` | 0.00359 | 0.0231 |
| 13 | `ma_cross_context__dist_high_w2` | 0.00347 | 0.0034 |
| 14 | `ma_geometry__dist_pct_rank_200` | 0.00316 | 0.0278 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__xlong_slope_20` | 3.71 ✅ |
| `ma_cross_context__bars_since_low_w1` | 2.14 ✅ |
| `ma_cross_context__dist_high_w2` | 2.11 ✅ |
| `ma_cross_context__dist_low_w2` | 1.94 ✅ |
| `ma_cross_context__di_minus` | 1.75 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.35 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.32 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.27 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.26 ✅ |
| `ma_cross_context__cusum_net_s` | 1.25 ✅ |
| `ma_geometry__lower_wick` | 1.21 ✅ |
| `ma_cross_context__squeeze_age` | 1.20 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.18 ✅ |
| `ma_cross_context__parkinson_20` | 1.17 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01390, top_mi=0.0337, max_vif=3.71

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

![joint_ma_cross_context_di_minus](plots/joint_ma_cross_context_di_minus.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)
