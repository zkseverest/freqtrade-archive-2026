# Feature Lab: pp_bch_fa_slf12

**Target:** `ma_cross_stop_survival` {'horizon': 12, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry_ext__dist_reg_slope_10` | 0.00773 | 0.0246 |
| 2 | `ma_cross_context__bb_width_20` | 0.00655 | 0.0009 |
| 3 | `ma_cross_context__vol_rank_200` | 0.00603 | 0.0062 |
| 4 | `ma_cross_context__vol_x_adx` | 0.00487 | 0.0235 |
| 5 | `ma_geometry__bar_range` | 0.00482 | 0.0033 |
| 6 | `ma_geometry__bar_above_long` | 0.00269 | 0.0126 |
| 7 | `ma_cross_context__bb_width_rank_200` | 0.00204 | 0.0043 |
| 8 | `ma_cross_context__cusum_bars_since_f` | 0.00151 | 0.0251 |
| 9 | `ma_geometry__lower_wick` | 0.00147 | 0.0082 |
| 10 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00146 | 0.0036 |
| 11 | `ma_cross_context__range_m1_over_w1` | 0.00138 | 0.0055 |
| 12 | `ma_geometry_ext__ribbon_width` | 0.00058 | 0.0155 |
| 13 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00045 | 0.0063 |
| 14 | `ma_geometry__slope_agree` | 0.00041 | 0.0238 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_rank_200` | 3.58 ✅ |
| `ma_cross_context__bb_width_rank_200` | 3.51 ✅ |
| `ma_cross_context__vol_x_adx` | 3.04 ✅ |
| `ma_cross_context__bb_width_20` | 2.33 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.82 ✅ |
| `ma_geometry__bar_range` | 1.72 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.66 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.65 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.45 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.41 ✅ |
| `ma_geometry__lower_wick` | 1.39 ✅ |
| `ma_geometry__bar_above_long` | 1.34 ✅ |
| `ma_geometry_ext__dist_reg_slope_10` | 1.21 ✅ |
| `ma_geometry__slope_agree` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00773, top_mi=0.0251, max_vif=3.58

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

![joint_ma_geometry_ext_dist_reg_slope_10](plots/joint_ma_geometry_ext_dist_reg_slope_10.png)
