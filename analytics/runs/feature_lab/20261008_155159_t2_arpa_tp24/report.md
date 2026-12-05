# Feature Lab: t2_arpa_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 5, 'long': 20, 'kind': 'ema'}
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
| 1 | `ma_geometry__bar_range` | 0.01775 | 0.0043 |
| 2 | `ma_cross_context__parkinson_20` | 0.01499 | 0.0004 |
| 3 | `ma_geometry__dist_lag3` | 0.00788 | 0.0000 |
| 4 | `ma_cross_context__cusum_bars_since_s` | 0.00772 | 0.0022 |
| 5 | `ma_geometry__dist_lag1` | 0.00606 | 0.0002 |
| 6 | `ma_geometry__efficiency_20` | 0.00567 | 0.0000 |
| 7 | `ma_cross_context__atr_ratio_7_28` | 0.00441 | 0.0133 |
| 8 | `ma_cross_context__di_ratio` | 0.00430 | 0.0025 |
| 9 | `ma_cross_context__cusum_net_f` | 0.00423 | 0.0023 |
| 10 | `ma_cross_context__bars_since_high_w1` | 0.00416 | 0.0146 |
| 11 | `ma_geometry__dist_std_20` | 0.00401 | 0.0000 |
| 12 | `ma_geometry__lower_wick` | 0.00399 | 0.0008 |
| 13 | `ma_geometry_ext__ribbon_order` | 0.00358 | 0.0001 |
| 14 | `ma_cross_context__squeeze_age` | 0.00355 | 0.0193 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag3` | 2.46 ✅ |
| `ma_geometry__dist_lag1` | 2.40 ✅ |
| `ma_geometry__bar_range` | 1.68 ✅ |
| `ma_cross_context__di_ratio` | 1.64 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.52 ✅ |
| `ma_geometry_ext__ribbon_order` | 1.52 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.49 ✅ |
| `ma_geometry__dist_std_20` | 1.45 ✅ |
| `ma_geometry__lower_wick` | 1.40 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.38 ✅ |
| `ma_cross_context__cusum_net_f` | 1.30 ✅ |
| `ma_cross_context__parkinson_20` | 1.23 ✅ |
| `ma_cross_context__squeeze_age` | 1.23 ✅ |
| `ma_geometry__efficiency_20` | 1.22 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01775, top_mi=0.0193, max_vif=2.46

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

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_dist_lag3](plots/joint_ma_geometry_dist_lag3.png)
