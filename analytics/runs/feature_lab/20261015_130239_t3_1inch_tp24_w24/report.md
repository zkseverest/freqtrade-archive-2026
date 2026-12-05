# Feature Lab: t3_1inch_tp24_w24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `1INCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__di_plus` | 0.01756 | 0.0257 |
| 2 | `ma_cross_context__dist_low_w2` | 0.01497 | 0.0080 |
| 3 | `ma_geometry_ext__dist_curv_10` | 0.01412 | 0.0308 |
| 4 | `ma_geometry__body` | 0.00711 | 0.0000 |
| 5 | `ma_geometry_ext__slope_short_std_20` | 0.00615 | 0.0317 |
| 6 | `ma_geometry__bar_range` | 0.00550 | 0.0079 |
| 7 | `ma_geometry__slope_short_streak` | 0.00537 | 0.0000 |
| 8 | `ma_geometry__dist_pct` | 0.00273 | 0.0011 |
| 9 | `ma_cross_context__atr_ratio_7_28` | 0.00229 | 0.0300 |
| 10 | `ma_cross_context__di_ratio` | 0.00225 | 0.0059 |
| 11 | `ma_cross_context__cusum_fill_pos_s` | 0.00203 | 0.0037 |
| 12 | `ma_geometry__prev_state_len` | 0.00176 | 0.0331 |
| 13 | `ma_cross_context__cusum_net_s` | 0.00166 | 0.0086 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__di_ratio` | 6.62 ⚠️ |
| `ma_cross_context__di_plus` | 6.36 ⚠️ |
| `ma_cross_context__cusum_net_s` | 4.70 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 4.39 ✅ |
| `ma_geometry_ext__dist_curv_10` | 3.27 ✅ |
| `ma_geometry__dist_pct` | 2.92 ✅ |
| `ma_geometry__body` | 2.61 ✅ |
| `ma_geometry__slope_short_streak` | 1.59 ✅ |
| `ma_geometry__bar_range` | 1.51 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.47 ✅ |
| `ma_cross_context__dist_low_w2` | 1.42 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.29 ✅ |
| `ma_geometry__prev_state_len` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01756, top_mi=0.0331, max_vif=6.62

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

![joint_ma_geometry_ext_dist_curv_10](plots/joint_ma_geometry_ext_dist_curv_10.png)
