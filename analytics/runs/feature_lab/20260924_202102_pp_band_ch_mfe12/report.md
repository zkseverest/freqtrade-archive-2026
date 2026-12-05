# Feature Lab: pp_band_ch_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__slope_short_10` | 0.01241 | 0.0487 |
| 2 | `ma_cross_context__bars_since_high_w1` | 0.01226 | 0.0099 |
| 3 | `ma_geometry__close_pos_in_bar` | 0.01100 | 0.0125 |
| 4 | `ma_cross_context__atr_ratio_7_28` | 0.00849 | 0.0226 |
| 5 | `ma_cross_context__di_plus` | 0.00810 | 0.0184 |
| 6 | `ma_geometry__dist_acc` | 0.00663 | 0.0000 |
| 7 | `ma_cross_context__dist_high_w2` | 0.00624 | 0.0375 |
| 8 | `ma_geometry__dist_max_20` | 0.00554 | 0.0202 |
| 9 | `ma_cross_context__squeeze_age` | 0.00307 | 0.0229 |
| 10 | `ma_geometry__lower_wick` | 0.00296 | 0.0000 |
| 11 | `ma_cross_context__bb_width_rank_200` | 0.00243 | 0.0128 |
| 12 | `ma_geometry_ext__px_above_short_frac_20` | 0.00207 | 0.0192 |
| 13 | `ma_geometry__dist_std_20` | 0.00175 | 0.0112 |
| 14 | `ma_geometry__bar_range` | 0.00158 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_max_20` | 1.99 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.91 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.75 ✅ |
| `ma_geometry__dist_acc` | 1.73 ✅ |
| `ma_geometry__dist_std_20` | 1.71 ✅ |
| `ma_cross_context__dist_high_w2` | 1.68 ✅ |
| `ma_geometry__lower_wick` | 1.68 ✅ |
| `ma_cross_context__di_plus` | 1.67 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.54 ✅ |
| `ma_geometry__bar_range` | 1.53 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.51 ✅ |
| `ma_cross_context__squeeze_age` | 1.43 ✅ |
| `ma_geometry__slope_short_10` | 1.30 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.20 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01241, top_mi=0.0487, max_vif=1.99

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

![joint_ma_cross_context_bars_since_high_w1](plots/joint_ma_cross_context_bars_since_high_w1.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)

![joint_ma_geometry_slope_short_10](plots/joint_ma_geometry_slope_short_10.png)
