# Feature Lab: t4_op_ss24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'margin', 'clip': 6.0, 'tp_mult': 6.0, 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `OP/USDT:USDT` | **TF:** `2h` | **Range:** `20230101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__dist_std_20` | 0.01772 | 0.0000 |
| 2 | `ma_cross_context__dist_high_w2` | 0.01645 | 0.0335 |
| 3 | `ma_cross_context__adx_fast_slow` | 0.01109 | 0.0350 |
| 4 | `ma_cross_context__atr_change_10` | 0.01023 | 0.0083 |
| 5 | `ma_cross_context__adx_14` | 0.00903 | 0.0724 |
| 6 | `ma_geometry__n_cross_50` | 0.00807 | 0.0148 |
| 7 | `ma_geometry__slope_long_r2_20` | 0.00793 | 0.0203 |
| 8 | `ma_geometry__n_cross_100` | 0.00606 | 0.0682 |
| 9 | `ma_cross_context__di_minus` | 0.00577 | 0.0348 |
| 10 | `ma_geometry__lower_wick` | 0.00575 | 0.0495 |
| 11 | `ma_cross_context__cusum_net_s` | 0.00360 | 0.0900 |
| 12 | `ma_cross_context__pos_in_w1` | 0.00351 | 0.0134 |
| 13 | `ma_geometry__close_pos_in_bar` | 0.00272 | 0.0306 |
| 14 | `ma_geometry__bar_range` | 0.00243 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__n_cross_100` | 2.73 ✅ |
| `ma_cross_context__pos_in_w1` | 2.65 ✅ |
| `ma_geometry__n_cross_50` | 2.62 ✅ |
| `ma_cross_context__di_minus` | 2.49 ✅ |
| `ma_geometry__dist_std_20` | 1.98 ✅ |
| `ma_geometry__lower_wick` | 1.88 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.69 ✅ |
| `ma_cross_context__adx_14` | 1.64 ✅ |
| `ma_cross_context__atr_change_10` | 1.62 ✅ |
| `ma_cross_context__cusum_net_s` | 1.62 ✅ |
| `ma_geometry__bar_range` | 1.56 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.33 ✅ |
| `ma_cross_context__dist_high_w2` | 1.33 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.29 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01772, top_mi=0.0900, max_vif=2.73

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

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)
