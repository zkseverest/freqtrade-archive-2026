# Feature Lab: t2_enj_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `ENJ/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__vol_rank_200` | 0.02861 | 0.0084 |
| 2 | `ma_cross_context__pos_in_w2` | 0.01411 | 0.0011 |
| 3 | `ma_cross_context__bb_width_20` | 0.01277 | 0.0288 |
| 4 | `ma_geometry__close_pos_in_bar` | 0.01045 | 0.0319 |
| 5 | `ma_geometry__slope_short_r2_10` | 0.00835 | 0.0170 |
| 6 | `ma_geometry__efficiency_20` | 0.00679 | 0.0151 |
| 7 | `ma_cross_context__cusum_bars_since_f` | 0.00591 | 0.0165 |
| 8 | `ma_cross_context__adx_28` | 0.00524 | 0.0169 |
| 9 | `ma_geometry__bar_range` | 0.00485 | 0.0000 |
| 10 | `ma_geometry_ext__ribbon_width` | 0.00484 | 0.0000 |
| 11 | `ma_geometry_ext__curv_short_5` | 0.00444 | 0.0225 |
| 12 | `ma_geometry_ext__slope_short_std_20` | 0.00302 | 0.0198 |
| 13 | `ma_cross_context__dist_low_w2` | 0.00256 | 0.0053 |
| 14 | `ma_geometry__dist_std_20` | 0.00256 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_low_w2` | 3.07 ✅ |
| `ma_cross_context__pos_in_w2` | 3.06 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.72 ✅ |
| `ma_geometry__dist_std_20` | 2.05 ✅ |
| `ma_cross_context__bb_width_20` | 1.95 ✅ |
| `ma_cross_context__adx_28` | 1.79 ✅ |
| `ma_cross_context__vol_rank_200` | 1.57 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.57 ✅ |
| `ma_geometry__efficiency_20` | 1.49 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.42 ✅ |
| `ma_geometry_ext__curv_short_5` | 1.37 ✅ |
| `ma_geometry__bar_range` | 1.26 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.12 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02861, top_mi=0.0319, max_vif=3.07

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

![joint_ma_cross_context_pos_in_w2](plots/joint_ma_cross_context_pos_in_w2.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
