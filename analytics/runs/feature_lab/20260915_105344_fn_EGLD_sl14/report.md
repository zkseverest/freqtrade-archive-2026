# Feature Lab: fn_EGLD_sl14

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.5, 'mode': 'margin', 'short': 10, 'long': 50, 'kind': 'wma'}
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
| 1 | `ma_cross_context__bb_width_20` | 0.02822 | 0.0495 |
| 2 | `ma_cross_context__dist_low_w2` | 0.01821 | 0.0428 |
| 3 | `ma_cross_context__parkinson_20` | 0.01790 | 0.0300 |
| 4 | `ma_cross_context__pos_in_w2` | 0.01196 | 0.0486 |
| 5 | `ma_cross_context__vol_rank_200` | 0.00920 | 0.0588 |
| 6 | `ma_cross_context__atr_ratio_7_28` | 0.00870 | 0.0065 |
| 7 | `ma_cross_context__di_minus` | 0.00826 | 0.0299 |
| 8 | `ma_geometry_ext__dist_reg_r2_10` | 0.00790 | 0.0021 |
| 9 | `ma_geometry__slope_short_r2_10` | 0.00745 | 0.0035 |
| 10 | `ma_geometry_ext__dist_curv_10` | 0.00707 | 0.0334 |
| 11 | `ma_cross_context__adx_14` | 0.00654 | 0.0510 |
| 12 | `ma_cross_context__gap_low_w1_m1` | 0.00625 | 0.0096 |
| 13 | `ma_cross_context__cusum_fill_neg_f` | 0.00604 | 0.0179 |
| 14 | `ma_geometry__slope_long_5` | 0.00600 | 0.0076 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__parkinson_20` | 4.31 ✅ |
| `ma_cross_context__bb_width_20` | 4.08 ✅ |
| `ma_geometry__slope_short_r2_10` | 3.95 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 3.86 ✅ |
| `ma_cross_context__pos_in_w2` | 3.45 ✅ |
| `ma_geometry_ext__dist_curv_10` | 2.44 ✅ |
| `ma_cross_context__dist_low_w2` | 2.39 ✅ |
| `ma_cross_context__di_minus` | 2.35 ✅ |
| `ma_cross_context__vol_rank_200` | 2.04 ✅ |
| `ma_geometry__slope_long_5` | 1.83 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.56 ✅ |
| `ma_cross_context__adx_14` | 1.47 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.38 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02822, top_mi=0.0588, max_vif=4.31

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

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)
