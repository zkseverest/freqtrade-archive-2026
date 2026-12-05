# Feature Lab: t2_arpa_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 1.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `ARPA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry_ext__ribbon_width` | 0.01158 | 0.0461 |
| 2 | `ma_cross_context__atr_ratio_7_28` | 0.01089 | 0.0188 |
| 3 | `ma_cross_context__cusum_bars_since_f` | 0.00933 | 0.0274 |
| 4 | `ma_geometry_ext__px_above_short_frac_20` | 0.00861 | 0.0327 |
| 5 | `ma_geometry__px_vs_short_pct` | 0.00680 | 0.1032 |
| 6 | `ma_cross_context__bars_since_high_w1` | 0.00626 | 0.0250 |
| 7 | `ma_cross_context__adx_rank_200` | 0.00623 | 0.0189 |
| 8 | `ma_geometry__slope_short_streak` | 0.00618 | 0.0226 |
| 9 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00530 | 0.0307 |
| 10 | `ma_cross_context__parkinson_20` | 0.00521 | 0.8323 |
| 11 | `ma_geometry__body` | 0.00462 | 0.0226 |
| 12 | `ma_geometry_ext__dist_curv_10` | 0.00422 | 0.0262 |
| 13 | `ma_geometry__bar_range` | 0.00405 | 0.0281 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__px_vs_short_pct` | 4.22 ✅ |
| `ma_geometry__body` | 4.01 ✅ |
| `ma_geometry_ext__dist_curv_10` | 2.97 ✅ |
| `ma_geometry__bar_range` | 1.42 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.38 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.37 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.36 ✅ |
| `ma_geometry__slope_short_streak` | 1.34 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.30 ✅ |
| `ma_cross_context__adx_rank_200` | 1.26 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.18 ✅ |
| `ma_cross_context__parkinson_20` | 1.16 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01158, top_mi=0.8323, max_vif=4.22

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

![joint_ma_cross_context_cusum_bars_since_f](plots/joint_ma_cross_context_cusum_bars_since_f.png)

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)
