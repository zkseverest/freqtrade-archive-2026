# Feature Lab: t3_trx_mae18_w24

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `TRX/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **97**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_20` | 0.01802 | 0.0113 |
| 2 | `ma_geometry__n_cross_100` | 0.01181 | 0.0207 |
| 3 | `ma_geometry__body_to_range` | 0.00919 | 0.0000 |
| 4 | `ma_geometry__slope_long_r2_20` | 0.00916 | 0.0016 |
| 5 | `ma_cross_context__di_plus` | 0.00748 | 0.0237 |
| 6 | `ma_cross_context__dist_high_w2` | 0.00728 | 0.0029 |
| 7 | `ma_cross_context__squeeze_age` | 0.00567 | 0.0028 |
| 8 | `ma_geometry__upper_wick` | 0.00553 | 0.0006 |
| 9 | `ma_cross_context__cusum_bars_since_s` | 0.00415 | 0.0064 |
| 10 | `ma_geometry__slope_short_10` | 0.00413 | 0.0360 |
| 11 | `ma_geometry__body` | 0.00338 | 0.0000 |
| 12 | `ma_cross_context__cusum_net_s` | 0.00288 | 0.0198 |
| 13 | `ma_cross_context__atr_ratio_7_28` | 0.00280 | 0.0044 |
| 14 | `ma_cross_context__adx_change_1` | 0.00237 | 0.0160 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__di_plus` | 1.78 ✅ |
| `ma_geometry__body` | 1.50 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.44 ✅ |
| `ma_geometry__upper_wick` | 1.38 ✅ |
| `ma_cross_context__cusum_net_s` | 1.37 ✅ |
| `ma_cross_context__dist_high_w2` | 1.27 ✅ |
| `ma_cross_context__squeeze_age` | 1.26 ✅ |
| `ma_cross_context__adx_change_1` | 1.26 ✅ |
| `ma_geometry__body_to_range` | 1.23 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.21 ✅ |
| `ma_geometry__slope_short_10` | 1.19 ✅ |
| `ma_cross_context__bb_width_20` | 1.18 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.15 ✅ |
| `ma_geometry__n_cross_100` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01802, top_mi=0.0360, max_vif=1.78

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

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)

![joint_ma_geometry_n_cross_100](plots/joint_ma_geometry_n_cross_100.png)
