# Feature Lab: pp_iota_ch_slf36

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 20, 'long': 100, 'kind': 'wma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__vol_rank_200` | 0.02189 | 0.0385 |
| 2 | `ma_geometry__close_pos_in_bar` | 0.01804 | 0.0000 |
| 3 | `ma_cross_context__di_plus` | 0.01745 | 0.0677 |
| 4 | `ma_cross_context__cusum_net_f` | 0.01353 | 0.0700 |
| 5 | `ma_geometry__dist_lag1` | 0.01140 | 0.0184 |
| 6 | `ma_cross_context__rvol_ratio_10_50` | 0.00713 | 0.0332 |
| 7 | `ma_geometry_ext__slope_short_std_20` | 0.00672 | 0.0229 |
| 8 | `ma_cross_context__dist_low_w1` | 0.00589 | 0.0291 |
| 9 | `ma_geometry__bar_range` | 0.00572 | 0.0093 |
| 10 | `ma_geometry__body_to_range` | 0.00516 | 0.0000 |
| 11 | `ma_geometry__n_cross_50` | 0.00452 | 0.0417 |
| 12 | `ma_geometry__dist_z_50` | 0.00415 | 0.0347 |
| 13 | `ma_cross_context__adx_change_1` | 0.00378 | 0.0515 |
| 14 | `ma_geometry_ext__ribbon_order` | 0.00356 | 0.0174 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_low_w1` | 4.16 ✅ |
| `ma_geometry__dist_lag1` | 3.62 ✅ |
| `ma_cross_context__di_plus` | 3.56 ✅ |
| `ma_geometry__dist_z_50` | 3.28 ✅ |
| `ma_geometry_ext__ribbon_order` | 1.90 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.53 ✅ |
| `ma_cross_context__vol_rank_200` | 1.50 ✅ |
| `ma_geometry__bar_range` | 1.49 ✅ |
| `ma_cross_context__cusum_net_f` | 1.45 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.41 ✅ |
| `ma_cross_context__adx_change_1` | 1.20 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.15 ✅ |
| `ma_geometry__body_to_range` | 1.11 ✅ |
| `ma_geometry__n_cross_50` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02189, top_mi=0.0700, max_vif=4.16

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)
