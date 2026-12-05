# Feature Lab: t2_enj_tp24_w24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `ENJ/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **92**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_rank_200` | 0.07507 | 0.0435 |
| 2 | `ma_cross_context__bb_width_20` | 0.06954 | 0.0523 |
| 3 | `ma_geometry__slope_short_r2_10` | 0.02558 | 0.0147 |
| 4 | `ma_cross_context__cusum_bars_since_f` | 0.01418 | 0.0086 |
| 5 | `ma_geometry__upper_wick` | 0.00624 | 0.0197 |
| 6 | `ma_cross_context__gap_low_w1_m1` | 0.00608 | 0.0535 |
| 7 | `ma_geometry_ext__ribbon_width` | 0.00573 | 0.0085 |
| 8 | `ma_cross_context__adx_28` | 0.00566 | 0.0109 |
| 9 | `ma_geometry_ext__xlong_slope_20` | 0.00495 | 0.0000 |
| 10 | `ma_geometry__slope_long_3` | 0.00440 | 0.0000 |
| 11 | `ma_geometry_ext__px_vs_xlong` | 0.00413 | 0.0046 |
| 12 | `ma_cross_context__bb_width_rank_200` | 0.00346 | 0.0057 |
| 13 | `ma_geometry_ext__slope_short_std_20` | 0.00327 | 0.0054 |
| 14 | `ma_geometry__slope_long_r2_20` | 0.00183 | 0.0241 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_rank_200` | 3.08 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 2.65 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 2.49 ✅ |
| `ma_cross_context__vol_rank_200` | 2.09 ✅ |
| `ma_cross_context__bb_width_20` | 2.03 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.02 ✅ |
| `ma_cross_context__adx_28` | 1.89 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.80 ✅ |
| `ma_geometry__slope_long_3` | 1.77 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.70 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.22 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.16 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.12 ✅ |
| `ma_geometry__upper_wick` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.07507, top_mi=0.0535, max_vif=3.08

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

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
