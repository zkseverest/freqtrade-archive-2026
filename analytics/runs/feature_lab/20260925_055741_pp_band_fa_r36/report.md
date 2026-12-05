# Feature Lab: pp_band_fa_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_20` | 0.01137 | 0.2915 |
| 2 | `ma_cross_context__vol_rank_200` | 0.00846 | 0.2124 |
| 3 | `ma_geometry__dist_max_20` | 0.00784 | 0.0229 |
| 4 | `ma_cross_context__natr_14` | 0.00669 | 1.0258 |
| 5 | `ma_geometry__slope_short_10` | 0.00669 | 0.0371 |
| 6 | `ma_cross_context__dist_low_m1` | 0.00584 | 0.0126 |
| 7 | `ma_geometry__approach_gap` | 0.00518 | 0.0257 |
| 8 | `ma_cross_context__rvol_ratio_10_50` | 0.00406 | 0.0105 |
| 9 | `ma_cross_context__cusum_net_f` | 0.00376 | 0.0036 |
| 10 | `ma_geometry__bar_above_long` | 0.00354 | 0.0315 |
| 11 | `ma_cross_context__adx_28` | 0.00354 | 0.0483 |
| 12 | `ma_geometry_ext__dist_reg_r2_10` | 0.00300 | 0.0063 |
| 13 | `ma_cross_context__pos_in_w1` | 0.00276 | 0.0050 |
| 14 | `ma_geometry_ext__ribbon_width` | 0.00267 | 0.0549 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__natr_14` | 4.10 ✅ |
| `ma_cross_context__bb_width_20` | 4.08 ✅ |
| `ma_cross_context__pos_in_w1` | 2.10 ✅ |
| `ma_geometry__bar_above_long` | 2.06 ✅ |
| `ma_cross_context__vol_rank_200` | 1.91 ✅ |
| `ma_geometry__dist_max_20` | 1.75 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.47 ✅ |
| `ma_cross_context__adx_28` | 1.40 ✅ |
| `ma_cross_context__dist_low_m1` | 1.40 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.38 ✅ |
| `ma_geometry__slope_short_10` | 1.31 ✅ |
| `ma_cross_context__cusum_net_f` | 1.30 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.28 ✅ |
| `ma_geometry__approach_gap` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01137, top_mi=1.0258, max_vif=4.10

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_dist_max_20](plots/joint_ma_geometry_dist_max_20.png)
