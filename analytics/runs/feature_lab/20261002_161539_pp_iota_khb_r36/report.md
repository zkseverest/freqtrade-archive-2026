# Feature Lab: pp_iota_khb_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **126**
- After correlation prune: **89**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__bar_range` | 0.02335 | 0.0000 |
| 2 | `ma_geometry__body_to_range` | 0.01239 | 0.0000 |
| 3 | `ma_cross_context__cusum_fill_pos_s` | 0.01234 | 0.0711 |
| 4 | `ma_cross_context__cusum_net_s` | 0.01106 | 0.0686 |
| 5 | `ma_cross_context__adx_28` | 0.01075 | 0.0567 |
| 6 | `ma_cross_context__di_plus` | 0.00806 | 0.0700 |
| 7 | `ma_geometry__efficiency_20` | 0.00705 | 0.0244 |
| 8 | `ma_cross_context__dist_high_w1` | 0.00653 | 0.0221 |
| 9 | `ma_geometry_ext__ribbon_width` | 0.00567 | 0.0010 |
| 10 | `ma_geometry_ext__curv_short_5` | 0.00540 | 0.0122 |
| 11 | `ma_geometry__dist_max_20` | 0.00507 | 0.0046 |
| 12 | `ma_geometry__dist_min_20` | 0.00435 | 0.0345 |
| 13 | `ma_geometry__dist_pct_rank_200` | 0.00425 | 0.0392 |
| 14 | `ma_cross_context__bb_width_20` | 0.00378 | 0.0515 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_net_s` | 4.51 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 4.04 ✅ |
| `ma_geometry__dist_max_20` | 3.85 ✅ |
| `ma_cross_context__dist_high_w1` | 3.78 ✅ |
| `ma_cross_context__di_plus` | 3.51 ✅ |
| `ma_geometry__dist_min_20` | 3.31 ✅ |
| `ma_geometry__efficiency_20` | 2.05 ✅ |
| `ma_geometry_ext__curv_short_5` | 2.04 ✅ |
| `ma_cross_context__bb_width_20` | 2.00 ✅ |
| `ma_geometry__bar_range` | 1.65 ✅ |
| `ma_cross_context__adx_28` | 1.46 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.43 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.23 ✅ |
| `ma_geometry__body_to_range` | 1.16 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02335, top_mi=0.0711, max_vif=4.51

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

![joint_ma_cross_context_cusum_fill_pos_s](plots/joint_ma_cross_context_cusum_fill_pos_s.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)
