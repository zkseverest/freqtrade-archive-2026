# Feature Lab: pp_hbar_fa_mae18

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__atr_ratio_7_28` | 0.01167 | 0.0433 |
| 2 | `ma_geometry_ext__bars_to_cross_est` | 0.01064 | 0.0066 |
| 3 | `ma_geometry__dist_z_50` | 0.00842 | 0.0692 |
| 4 | `ma_geometry__lower_wick` | 0.00605 | 0.0280 |
| 5 | `ma_cross_context__bb_pos_20` | 0.00444 | 0.0177 |
| 6 | `ma_cross_context__cusum_net_s` | 0.00423 | 0.0123 |
| 7 | `ma_cross_context__dist_low_m1` | 0.00394 | 0.0207 |
| 8 | `ma_geometry_ext__curv_long_10` | 0.00390 | 0.0319 |
| 9 | `ma_geometry__slope_short_streak` | 0.00326 | 0.0760 |
| 10 | `ma_geometry__upper_wick` | 0.00304 | 0.0117 |
| 11 | `ma_geometry__dist_max_20` | 0.00276 | 0.0012 |
| 12 | `ma_cross_context__di_minus` | 0.00263 | 0.0221 |
| 13 | `ma_cross_context__dist_high_w2` | 0.00224 | 0.0132 |
| 14 | `ma_cross_context__cusum_fill_neg_s` | 0.00174 | 0.0399 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_net_s` | 5.79 ⚠️ |
| `ma_cross_context__cusum_fill_neg_s` | 4.62 ✅ |
| `ma_cross_context__bb_pos_20` | 3.15 ✅ |
| `ma_geometry__dist_z_50` | 2.71 ✅ |
| `ma_geometry_ext__curv_long_10` | 2.26 ✅ |
| `ma_cross_context__dist_high_w2` | 2.14 ✅ |
| `ma_cross_context__di_minus` | 2.02 ✅ |
| `ma_geometry__dist_max_20` | 1.97 ✅ |
| `ma_geometry__slope_short_streak` | 1.77 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.30 ✅ |
| `ma_cross_context__dist_low_m1` | 1.30 ✅ |
| `ma_geometry__lower_wick` | 1.18 ✅ |
| `ma_geometry__upper_wick` | 1.09 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01167, top_mi=0.0760, max_vif=5.79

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

![joint_ma_geometry_dist_z_50](plots/joint_ma_geometry_dist_z_50.png)

![joint_ma_geometry_ext_bars_to_cross_est](plots/joint_ma_geometry_ext_bars_to_cross_est.png)
