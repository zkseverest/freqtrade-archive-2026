# Feature Lab: t2_arpa_r96

**Target:** `ma_cross_outcome` {'horizon': 96, 'sl_mult': 1.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `ARPA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__rvol_ratio_10_50` | 0.01288 | 0.0808 |
| 2 | `ma_geometry__px_vs_short_pct` | 0.01283 | 0.1166 |
| 3 | `ma_cross_context__dist_high_w1` | 0.01096 | 0.0207 |
| 4 | `ma_cross_context__atr_ratio_7_28` | 0.01056 | 0.0184 |
| 5 | `ma_cross_context__cusum_bars_since_f` | 0.00964 | 0.0411 |
| 6 | `ma_cross_context__di_ratio` | 0.00927 | 0.0215 |
| 7 | `ma_geometry_ext__ribbon_width` | 0.00885 | 0.0590 |
| 8 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00769 | 0.0392 |
| 9 | `ma_cross_context__adx_fast_slow` | 0.00737 | 0.0342 |
| 10 | `ma_geometry__dist_max_20` | 0.00726 | 0.0249 |
| 11 | `ma_cross_context__dist_low_w2` | 0.00696 | 0.0295 |
| 12 | `ma_geometry__dist_min_20` | 0.00641 | 0.0288 |
| 13 | `ma_cross_context__bars_since_high_w1` | 0.00639 | 0.0230 |
| 14 | `ma_geometry__slope_short_streak` | 0.00523 | 0.0233 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_min_20` | 2.93 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.29 ✅ |
| `ma_cross_context__dist_high_w1` | 2.16 ✅ |
| `ma_geometry__px_vs_short_pct` | 2.16 ✅ |
| `ma_geometry__dist_max_20` | 2.11 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 2.06 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.90 ✅ |
| `ma_geometry__slope_short_streak` | 1.63 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.60 ✅ |
| `ma_cross_context__di_ratio` | 1.50 ✅ |
| `ma_cross_context__dist_low_w2` | 1.44 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.31 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.21 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01288, top_mi=0.1166, max_vif=2.93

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

![joint_ma_cross_context_dist_high_w1](plots/joint_ma_cross_context_dist_high_w1.png)

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)

![joint_ma_geometry_px_vs_short_pct](plots/joint_ma_geometry_px_vs_short_pct.png)
