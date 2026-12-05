# Feature Lab: t2_egld_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `EGLD/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__adx_28` | 0.02785 | 0.0260 |
| 2 | `ma_geometry__dist_std_20` | 0.02101 | 0.0034 |
| 3 | `ma_cross_context__vol_rank_200` | 0.01337 | 0.0228 |
| 4 | `ma_geometry__approach_gap` | 0.01212 | 0.0000 |
| 5 | `ma_cross_context__pos_in_m1` | 0.00798 | 0.0051 |
| 6 | `ma_cross_context__cusum_fill_pos_s` | 0.00794 | 0.0241 |
| 7 | `ma_cross_context__range_w1` | 0.00760 | 0.0246 |
| 8 | `ma_geometry__prev_state_len` | 0.00581 | 0.0329 |
| 9 | `ma_cross_context__atr_ratio_7_28` | 0.00569 | 0.0201 |
| 10 | `ma_geometry__efficiency_20` | 0.00559 | 0.0137 |
| 11 | `ma_geometry__dist_min_20` | 0.00346 | 0.0000 |
| 12 | `ma_cross_context__cusum_fill_neg_s` | 0.00298 | 0.0061 |
| 13 | `ma_geometry_ext__slope_rank_short_100` | 0.00284 | 0.0076 |
| 14 | `ma_cross_context__adx_slope_5` | 0.00272 | 0.0039 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_min_20` | 3.25 ✅ |
| `ma_geometry__dist_std_20` | 2.89 ✅ |
| `ma_geometry_ext__slope_rank_short_100` | 2.64 ✅ |
| `ma_cross_context__range_w1` | 2.39 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.79 ✅ |
| `ma_cross_context__adx_28` | 1.78 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.78 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.74 ✅ |
| `ma_cross_context__adx_slope_5` | 1.70 ✅ |
| `ma_cross_context__vol_rank_200` | 1.48 ✅ |
| `ma_cross_context__pos_in_m1` | 1.33 ✅ |
| `ma_geometry__efficiency_20` | 1.20 ✅ |
| `ma_geometry__prev_state_len` | 1.17 ✅ |
| `ma_geometry__approach_gap` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02785, top_mi=0.0329, max_vif=3.25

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

![joint_ma_cross_context_adx_28](plots/joint_ma_cross_context_adx_28.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)
