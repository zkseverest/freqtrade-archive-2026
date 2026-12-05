# Feature Lab: t4_sui_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 8.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `SUI/USDT:USDT` | **TF:** `2h` | **Range:** `20240101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **88**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_high_w2` | 0.03532 | 0.0711 |
| 2 | `ma_cross_context__adx_rank_200` | 0.03329 | 0.0603 |
| 3 | `ma_cross_context__bb_width_rank_200` | 0.02608 | 0.1186 |
| 4 | `ma_cross_context__pos_in_w2` | 0.01288 | 0.0185 |
| 5 | `ma_geometry__n_cross_100` | 0.01056 | 0.0891 |
| 6 | `ma_geometry_ext__bars_to_cross_est` | 0.01045 | 0.0185 |
| 7 | `ma_cross_context__dist_low_w2` | 0.00988 | 0.0885 |
| 8 | `ma_cross_context__adx_change_1` | 0.00929 | 0.0121 |
| 9 | `ma_cross_context__rvol_20` | 0.00916 | 0.0602 |
| 10 | `ma_cross_context__dist_low_w1` | 0.00829 | 0.0029 |
| 11 | `ma_geometry__dist_z_50` | 0.00564 | 0.0113 |
| 12 | `ma_cross_context__cusum_net_f` | 0.00516 | 0.0248 |
| 13 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00297 | 0.0654 |
| 14 | `ma_cross_context__dist_high_w1` | 0.00259 | 0.0492 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w2` | 9.16 ⚠️ |
| `ma_cross_context__dist_low_w2` | 6.37 ⚠️ |
| `ma_cross_context__dist_high_w2` | 5.05 ⚠️ |
| `ma_geometry__dist_z_50` | 3.69 ✅ |
| `ma_cross_context__dist_high_w1` | 3.04 ✅ |
| `ma_cross_context__dist_low_w1` | 2.74 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.37 ✅ |
| `ma_cross_context__rvol_20` | 1.84 ✅ |
| `ma_cross_context__adx_rank_200` | 1.45 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.33 ✅ |
| `ma_cross_context__cusum_net_f` | 1.24 ✅ |
| `ma_geometry__n_cross_100` | 1.16 ✅ |
| `ma_cross_context__adx_change_1` | 1.06 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03532, top_mi=0.1186, max_vif=9.16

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

![joint_ma_cross_context_adx_rank_200](plots/joint_ma_cross_context_adx_rank_200.png)

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)
