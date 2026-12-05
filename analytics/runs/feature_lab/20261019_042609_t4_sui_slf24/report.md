# Feature Lab: t4_sui_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 8.0, 'short': 10, 'long': 40, 'kind': 'ema'}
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
| 1 | `ma_cross_context__pos_in_w2` | 0.01721 | 0.0434 |
| 2 | `ma_cross_context__adx_rank_200` | 0.00768 | 0.0144 |
| 3 | `ma_cross_context__parkinson_20` | 0.00753 | 0.0077 |
| 4 | `ma_cross_context__dist_low_w2` | 0.00647 | 0.0051 |
| 5 | `ma_cross_context__atr_ratio_7_28` | 0.00632 | 0.0753 |
| 6 | `ma_geometry__lower_wick` | 0.00584 | 0.0397 |
| 7 | `ma_cross_context__atr_change_10` | 0.00526 | 0.0137 |
| 8 | `ma_geometry_ext__ribbon_width` | 0.00479 | 0.0017 |
| 9 | `ma_cross_context__bb_width_20` | 0.00410 | 0.0285 |
| 10 | `ma_cross_context__rvol_20` | 0.00314 | 0.0088 |
| 11 | `ma_cross_context__adx_change_1` | 0.00250 | 0.0326 |
| 12 | `ma_cross_context__adx_slope_5` | 0.00209 | 0.0147 |
| 13 | `ma_geometry__body` | 0.00203 | 0.0406 |
| 14 | `ma_cross_context__vol_rank_200` | 0.00198 | 0.0732 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__rvol_20` | 9.71 ⚠️ |
| `ma_cross_context__parkinson_20` | 6.90 ⚠️ |
| `ma_cross_context__bb_width_20` | 4.52 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 4.01 ✅ |
| `ma_cross_context__atr_change_10` | 3.83 ✅ |
| `ma_cross_context__pos_in_w2` | 3.06 ✅ |
| `ma_cross_context__dist_low_w2` | 3.00 ✅ |
| `ma_cross_context__adx_slope_5` | 2.35 ✅ |
| `ma_cross_context__vol_rank_200` | 2.25 ✅ |
| `ma_cross_context__adx_change_1` | 2.12 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.60 ✅ |
| `ma_geometry__lower_wick` | 1.47 ✅ |
| `ma_cross_context__adx_rank_200` | 1.40 ✅ |
| `ma_geometry__body` | 1.39 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01721, top_mi=0.0753, max_vif=9.71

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_pos_in_w2](plots/joint_ma_cross_context_pos_in_w2.png)
