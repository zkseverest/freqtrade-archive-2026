# Feature Lab: t2_ltc_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `LTC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_rank_200` | 0.02326 | 0.0446 |
| 2 | `ma_cross_context__parkinson_20` | 0.02189 | 0.0450 |
| 3 | `ma_geometry__upper_wick` | 0.01582 | 0.0278 |
| 4 | `ma_cross_context__adx_28` | 0.00948 | 0.0132 |
| 5 | `ma_cross_context__vol_rank_200` | 0.00900 | 0.0360 |
| 6 | `ma_cross_context__adx_14` | 0.00826 | 0.0388 |
| 7 | `ma_cross_context__cusum_bars_since_s` | 0.00415 | 0.0143 |
| 8 | `ma_geometry_ext__dist_reg_r2_10` | 0.00300 | 0.0035 |
| 9 | `ma_geometry__lower_wick` | 0.00291 | 0.0169 |
| 10 | `ma_cross_context__cusum_fill_neg_f` | 0.00287 | 0.0349 |
| 11 | `ma_geometry__close_pos_in_bar` | 0.00282 | 0.0000 |
| 12 | `ma_cross_context__dist_low_w2` | 0.00244 | 0.0174 |
| 13 | `ma_cross_context__di_minus` | 0.00237 | 0.0258 |
| 14 | `ma_geometry__slope_long_r2_20` | 0.00225 | 0.0164 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_rank_200` | 2.87 ✅ |
| `ma_cross_context__adx_14` | 2.80 ✅ |
| `ma_cross_context__adx_28` | 2.70 ✅ |
| `ma_cross_context__vol_rank_200` | 2.37 ✅ |
| `ma_cross_context__di_minus` | 1.81 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.61 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.52 ✅ |
| `ma_geometry__lower_wick` | 1.50 ✅ |
| `ma_cross_context__parkinson_20` | 1.38 ✅ |
| `ma_cross_context__dist_low_w2` | 1.32 ✅ |
| `ma_geometry__upper_wick` | 1.25 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.23 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.22 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02326, top_mi=0.0450, max_vif=2.87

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

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
