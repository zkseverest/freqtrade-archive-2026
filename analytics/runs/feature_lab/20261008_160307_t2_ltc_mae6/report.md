# Feature Lab: t2_ltc_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `LTC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__squeeze_age` | 0.02484 | 0.0038 |
| 2 | `ma_geometry__slope_short_r2_10` | 0.00906 | 0.0000 |
| 3 | `ma_geometry__lower_wick` | 0.00895 | 0.0521 |
| 4 | `ma_cross_context__cusum_bars_since_s` | 0.00798 | 0.0323 |
| 5 | `ma_geometry__slope_long_5` | 0.00771 | 0.0000 |
| 6 | `ma_cross_context__bb_width_20` | 0.00737 | 0.0186 |
| 7 | `ma_cross_context__dist_high_w1` | 0.00625 | 0.0303 |
| 8 | `ma_geometry__efficiency_20` | 0.00385 | 0.0000 |
| 9 | `ma_geometry__upper_wick` | 0.00336 | 0.0000 |
| 10 | `ma_geometry__close_pos_in_bar` | 0.00270 | 0.0000 |
| 11 | `ma_geometry__px_vs_long_pct` | 0.00251 | 0.0000 |
| 12 | `ma_geometry_ext__slope_rank_short_100` | 0.00247 | 0.0000 |
| 13 | `ma_geometry__n_cross_50` | 0.00244 | 0.0201 |
| 14 | `ma_cross_context__adx_change_1` | 0.00215 | 0.0063 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__px_vs_long_pct` | 2.80 ✅ |
| `ma_geometry_ext__slope_rank_short_100` | 2.57 ✅ |
| `ma_cross_context__dist_high_w1` | 2.10 ✅ |
| `ma_geometry__slope_long_5` | 1.55 ✅ |
| `ma_cross_context__adx_change_1` | 1.49 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.48 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.35 ✅ |
| `ma_geometry__lower_wick` | 1.35 ✅ |
| `ma_geometry__upper_wick` | 1.27 ✅ |
| `ma_cross_context__bb_width_20` | 1.26 ✅ |
| `ma_cross_context__squeeze_age` | 1.25 ✅ |
| `ma_geometry__efficiency_20` | 1.19 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.15 ✅ |
| `ma_geometry__n_cross_50` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02484, top_mi=0.0521, max_vif=2.80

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

![joint_ma_cross_context_squeeze_age](plots/joint_ma_cross_context_squeeze_age.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
