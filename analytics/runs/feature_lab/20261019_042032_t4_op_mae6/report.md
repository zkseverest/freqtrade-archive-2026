# Feature Lab: t4_op_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'ema'}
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
| 1 | `ma_geometry__close_pos_in_bar` | 0.04056 | 0.0000 |
| 2 | `ma_cross_context__gap_high_w1_m1` | 0.02440 | 0.0303 |
| 3 | `ma_geometry_ext__curv_long_10` | 0.02202 | 0.0474 |
| 4 | `ma_geometry_ext__px_vs_xlong` | 0.00986 | 0.0000 |
| 5 | `ma_cross_context__atr_change_10` | 0.00866 | 0.0202 |
| 6 | `ma_geometry__body` | 0.00865 | 0.0000 |
| 7 | `ma_cross_context__cusum_net_f` | 0.00528 | 0.0321 |
| 8 | `ma_cross_context__di_agree_dir` | 0.00337 | 0.0185 |
| 9 | `ma_geometry__dist_lag5` | 0.00266 | 0.0186 |
| 10 | `ma_geometry__bar_range` | 0.00257 | 0.0063 |
| 11 | `ma_cross_context__range_w1` | 0.00172 | 0.0337 |
| 12 | `ma_geometry__upper_wick` | 0.00152 | 0.0000 |
| 13 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00077 | 0.0366 |
| 14 | `ma_geometry__dist_std_20` | 0.00076 | 0.0450 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 5.20 ⚠️ |
| `ma_geometry__body` | 4.43 ✅ |
| `ma_geometry__dist_lag5` | 4.36 ✅ |
| `ma_geometry__close_pos_in_bar` | 3.49 ✅ |
| `ma_geometry_ext__curv_long_10` | 2.94 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 2.36 ✅ |
| `ma_cross_context__range_w1` | 2.11 ✅ |
| `ma_geometry__dist_std_20` | 1.82 ✅ |
| `ma_cross_context__atr_change_10` | 1.69 ✅ |
| `ma_cross_context__cusum_net_f` | 1.63 ✅ |
| `ma_geometry__upper_wick` | 1.60 ✅ |
| `ma_geometry__bar_range` | 1.45 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.28 ✅ |
| `ma_cross_context__di_agree_dir` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04056, top_mi=0.0474, max_vif=5.20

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

![joint_ma_cross_context_gap_high_w1_m1](plots/joint_ma_cross_context_gap_high_w1_m1.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)

![joint_ma_geometry_ext_curv_long_10](plots/joint_ma_geometry_ext_curv_long_10.png)
