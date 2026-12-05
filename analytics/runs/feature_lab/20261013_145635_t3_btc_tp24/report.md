# Feature Lab: t3_btc_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `BTC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.02597 | 0.0846 |
| 2 | `ma_cross_context__adx_14` | 0.02262 | 0.0051 |
| 3 | `ma_cross_context__adx_slope_5` | 0.01375 | 0.0112 |
| 4 | `ma_geometry__close_pos_in_bar` | 0.01047 | 0.0000 |
| 5 | `ma_geometry_ext__bars_to_cross_est` | 0.00741 | 0.0318 |
| 6 | `ma_geometry_ext__dist_reg_r2_10` | 0.00626 | 0.0044 |
| 7 | `ma_cross_context__adx_change_1` | 0.00568 | 0.0130 |
| 8 | `ma_cross_context__atr_change_10` | 0.00472 | 0.0114 |
| 9 | `ma_geometry_ext__slope_short_std_20` | 0.00464 | 0.0196 |
| 10 | `ma_geometry__slope_short_r2_10` | 0.00421 | 0.0000 |
| 11 | `ma_geometry__dist_max_20` | 0.00398 | 0.0018 |
| 12 | `ma_geometry__lower_wick` | 0.00388 | 0.0000 |
| 13 | `ma_geometry__body` | 0.00332 | 0.0057 |
| 14 | `ma_geometry__dist_pct_rank_200` | 0.00219 | 0.0386 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__adx_change_1` | 2.53 ✅ |
| `ma_geometry__slope_short_r2_10` | 2.40 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 2.38 ✅ |
| `ma_geometry__body` | 2.35 ✅ |
| `ma_cross_context__adx_slope_5` | 2.30 ✅ |
| `ma_geometry__close_pos_in_bar` | 2.22 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.63 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.60 ✅ |
| `ma_cross_context__adx_14` | 1.55 ✅ |
| `ma_geometry__lower_wick` | 1.51 ✅ |
| `ma_cross_context__atr_change_10` | 1.41 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.34 ✅ |
| `ma_cross_context__parkinson_20` | 1.17 ✅ |
| `ma_geometry__dist_max_20` | 1.15 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02597, top_mi=0.0846, max_vif=2.53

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

![joint_ma_cross_context_adx_14](plots/joint_ma_cross_context_adx_14.png)

![joint_ma_cross_context_adx_slope_5](plots/joint_ma_cross_context_adx_slope_5.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)
