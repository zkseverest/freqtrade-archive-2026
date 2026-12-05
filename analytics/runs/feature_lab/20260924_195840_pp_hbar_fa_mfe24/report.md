# Feature Lab: pp_hbar_fa_mfe24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_20` | 0.01099 | 0.0114 |
| 2 | `ma_cross_context__parkinson_20` | 0.00804 | 0.0450 |
| 3 | `ma_cross_context__dist_high_w2` | 0.00629 | 0.0099 |
| 4 | `ma_cross_context__di_plus` | 0.00445 | 0.0405 |
| 5 | `ma_cross_context__cusum_fill_neg_s` | 0.00337 | 0.0074 |
| 6 | `ma_geometry_ext__slope_short_std_20` | 0.00317 | 0.0106 |
| 7 | `ma_cross_context__dist_low_w2` | 0.00295 | 0.0092 |
| 8 | `ma_cross_context__pos_in_m1` | 0.00233 | 0.0126 |
| 9 | `ma_cross_context__dist_low_m1` | 0.00224 | 0.0105 |
| 10 | `ma_cross_context__cusum_bars_since_s` | 0.00194 | 0.0124 |
| 11 | `ma_cross_context__bars_since_low_w1` | 0.00175 | 0.0020 |
| 12 | `ma_geometry__dist_max_20` | 0.00170 | 0.0170 |
| 13 | `ma_geometry_ext__px_above_short_frac_20` | 0.00147 | 0.0023 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 3.93 ✅ |
| `ma_cross_context__pos_in_m1` | 3.80 ✅ |
| `ma_cross_context__parkinson_20` | 3.48 ✅ |
| `ma_cross_context__dist_low_m1` | 3.40 ✅ |
| `ma_cross_context__dist_low_w2` | 2.52 ✅ |
| `ma_geometry__dist_max_20` | 2.19 ✅ |
| `ma_cross_context__dist_high_w2` | 2.02 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.73 ✅ |
| `ma_cross_context__di_plus` | 1.56 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.52 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.50 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.37 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.31 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01099, top_mi=0.0450, max_vif=3.93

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

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)
