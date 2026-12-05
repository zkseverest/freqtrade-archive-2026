# Feature Lab: t3_1inch_mae18

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `1INCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.06871 | 0.0200 |
| 2 | `ma_cross_context__vol_x_adx` | 0.02314 | 0.0488 |
| 3 | `ma_geometry__body` | 0.01850 | 0.0000 |
| 4 | `ma_cross_context__cusum_align_f_s` | 0.01569 | 0.0161 |
| 5 | `ma_cross_context__cusum_fill_neg_f` | 0.01497 | 0.0181 |
| 6 | `ma_geometry_ext__short_vs_mid` | 0.01256 | 0.0093 |
| 7 | `ma_geometry__dist_pct` | 0.01111 | 0.0073 |
| 8 | `ma_geometry_ext__slope_short_std_20` | 0.00934 | 0.0370 |
| 9 | `ma_geometry__upper_wick` | 0.00898 | 0.0337 |
| 10 | `ma_cross_context__dist_low_w2` | 0.00896 | 0.0006 |
| 11 | `ma_geometry__slope_long_10` | 0.00861 | 0.0225 |
| 12 | `ma_geometry__bar_range` | 0.00855 | 0.0150 |
| 13 | `ma_geometry__efficiency_20` | 0.00652 | 0.0098 |
| 14 | `ma_cross_context__di_plus` | 0.00583 | 0.0166 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_pct` | 3.25 ✅ |
| `ma_geometry_ext__short_vs_mid` | 2.85 ✅ |
| `ma_cross_context__di_plus` | 2.67 ✅ |
| `ma_geometry__body` | 2.23 ✅ |
| `ma_geometry__slope_long_10` | 1.81 ✅ |
| `ma_geometry__bar_range` | 1.43 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.43 ✅ |
| `ma_cross_context__dist_low_w2` | 1.40 ✅ |
| `ma_cross_context__vol_x_adx` | 1.32 ✅ |
| `ma_cross_context__parkinson_20` | 1.22 ✅ |
| `ma_geometry__upper_wick` | 1.22 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.15 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.13 ✅ |
| `ma_geometry__efficiency_20` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.06871, top_mi=0.0488, max_vif=3.25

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

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)
