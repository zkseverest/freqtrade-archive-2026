# Feature Lab: t4_op_rp24

**Target:** `ma_cross_path` {'horizon': 24, 'mode': 'regime_persist', 'short': 10, 'long': 40, 'kind': 'ema'}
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
| 1 | `ma_geometry__dist_max_20` | 0.01606 | 0.0000 |
| 2 | `ma_cross_context__adx_fast_slow` | 0.01316 | 0.0397 |
| 3 | `ma_geometry__slope_long_r2_20` | 0.01032 | 0.0395 |
| 4 | `ma_cross_context__dist_high_w2` | 0.00972 | 0.0269 |
| 5 | `ma_cross_context__atr_change_10` | 0.00624 | 0.0037 |
| 6 | `ma_geometry__dist_pct_rank_200` | 0.00611 | 0.0265 |
| 7 | `ma_cross_context__di_minus` | 0.00539 | 0.0733 |
| 8 | `ma_cross_context__dist_high_w1` | 0.00493 | 0.0250 |
| 9 | `ma_geometry__prev_state_len` | 0.00414 | 0.0686 |
| 10 | `ma_cross_context__pos_in_w1` | 0.00357 | 0.0438 |
| 11 | `ma_geometry_ext__atr_vs_dist` | 0.00325 | 0.0231 |
| 12 | `ma_cross_context__di_ratio` | 0.00323 | 0.0120 |
| 13 | `ma_cross_context__adx_14` | 0.00286 | 0.0652 |
| 14 | `ma_geometry__approach_gap` | 0.00251 | 0.0582 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__di_ratio` | 7.62 ⚠️ |
| `ma_cross_context__di_minus` | 6.22 ⚠️ |
| `ma_cross_context__pos_in_w1` | 4.93 ✅ |
| `ma_cross_context__dist_high_w1` | 3.94 ✅ |
| `ma_geometry__dist_pct_rank_200` | 2.19 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 2.01 ✅ |
| `ma_geometry__dist_max_20` | 1.79 ✅ |
| `ma_cross_context__atr_change_10` | 1.70 ✅ |
| `ma_geometry__prev_state_len` | 1.53 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.49 ✅ |
| `ma_cross_context__dist_high_w2` | 1.48 ✅ |
| `ma_cross_context__adx_14` | 1.32 ✅ |
| `ma_geometry__approach_gap` | 1.32 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01606, top_mi=0.0733, max_vif=7.62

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

![joint_ma_geometry_dist_max_20](plots/joint_ma_geometry_dist_max_20.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
