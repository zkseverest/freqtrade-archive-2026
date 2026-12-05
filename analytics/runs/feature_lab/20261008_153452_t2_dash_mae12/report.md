# Feature Lab: t2_dash_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `DASH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__efficiency_20` | 0.03134 | 0.0284 |
| 2 | `ma_cross_context__cusum_fill_neg_s` | 0.02394 | 0.0066 |
| 3 | `ma_cross_context__parkinson_20` | 0.01764 | 0.0064 |
| 4 | `ma_cross_context__dist_high_w1` | 0.00956 | 0.0105 |
| 5 | `ma_cross_context__di_agree_dir` | 0.00872 | 0.0190 |
| 6 | `ma_geometry_ext__px_vs_xlong` | 0.00823 | 0.0117 |
| 7 | `ma_cross_context__di_minus` | 0.00700 | 0.0044 |
| 8 | `ma_geometry__n_cross_100` | 0.00700 | 0.0000 |
| 9 | `ma_cross_context__atr_change_10` | 0.00609 | 0.0109 |
| 10 | `ma_geometry__dist_min_20` | 0.00517 | 0.0000 |
| 11 | `ma_geometry__bar_range` | 0.00410 | 0.0000 |
| 12 | `ma_cross_context__cusum_rate_96` | 0.00285 | 0.0207 |
| 13 | `ma_geometry__slope_long_r2_20` | 0.00277 | 0.0372 |
| 14 | `ma_geometry__dist_std_20` | 0.00274 | 0.0119 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_min_20` | 2.41 ✅ |
| `ma_cross_context__di_minus` | 2.20 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 2.17 ✅ |
| `ma_geometry__dist_std_20` | 2.11 ✅ |
| `ma_cross_context__dist_high_w1` | 1.66 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.55 ✅ |
| `ma_cross_context__atr_change_10` | 1.49 ✅ |
| `ma_geometry__efficiency_20` | 1.24 ✅ |
| `ma_geometry__bar_range` | 1.19 ✅ |
| `ma_cross_context__parkinson_20` | 1.17 ✅ |
| `ma_geometry__n_cross_100` | 1.17 ✅ |
| `ma_cross_context__di_agree_dir` | 1.15 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.15 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03134, top_mi=0.0372, max_vif=2.41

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

![joint_ma_cross_context_cusum_fill_neg_s](plots/joint_ma_cross_context_cusum_fill_neg_s.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)
