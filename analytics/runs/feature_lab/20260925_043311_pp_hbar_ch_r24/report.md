# Feature Lab: pp_hbar_ch_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **126**
- After correlation prune: **86**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__adx_fast_slow` | 0.01977 | 0.0413 |
| 2 | `ma_cross_context__parkinson_20` | 0.01876 | 0.1895 |
| 3 | `ma_cross_context__atr_ratio_7_28` | 0.01768 | 0.0216 |
| 4 | `ma_cross_context__pos_in_m1` | 0.01135 | 0.0553 |
| 5 | `ma_cross_context__adx_change_1` | 0.01014 | 0.0444 |
| 6 | `ma_geometry__lower_wick` | 0.00934 | 0.0000 |
| 7 | `ma_cross_context__cusum_fill_neg_s` | 0.00580 | 0.0990 |
| 8 | `ma_geometry__efficiency_20` | 0.00512 | 0.0483 |
| 9 | `ma_cross_context__gap_high_w1_m1` | 0.00498 | 0.0826 |
| 10 | `ma_geometry__dist_min_20` | 0.00405 | 0.0452 |
| 11 | `ma_cross_context__expansion_age` | 0.00268 | 0.0071 |
| 12 | `ma_geometry_ext__ribbon_width` | 0.00227 | 0.0999 |
| 13 | `ma_cross_context__dist_low_m1` | 0.00175 | 0.1010 |
| 14 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00160 | 0.0473 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_low_m1` | 4.66 ✅ |
| `ma_cross_context__pos_in_m1` | 4.38 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 4.19 ✅ |
| `ma_geometry__dist_min_20` | 2.62 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.11 ✅ |
| `ma_geometry__efficiency_20` | 1.94 ✅ |
| `ma_cross_context__adx_change_1` | 1.74 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.52 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.52 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.45 ✅ |
| `ma_cross_context__expansion_age` | 1.29 ✅ |
| `ma_cross_context__parkinson_20` | 1.26 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.22 ✅ |
| `ma_geometry__lower_wick` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01977, top_mi=0.1895, max_vif=4.66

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

![joint_ma_cross_context_adx_fast_slow](plots/joint_ma_cross_context_adx_fast_slow.png)

![joint_ma_cross_context_atr_ratio_7_28](plots/joint_ma_cross_context_atr_ratio_7_28.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)
