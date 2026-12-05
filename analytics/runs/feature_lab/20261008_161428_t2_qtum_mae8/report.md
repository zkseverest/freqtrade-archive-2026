# Feature Lab: t2_qtum_mae8

**Target:** `ma_cross_quality` {'horizon': 8, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `QTUM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **99**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__natr_14` | 0.02915 | 0.0094 |
| 2 | `ma_geometry__close_pos_in_bar` | 0.01385 | 0.0318 |
| 3 | `ma_geometry_ext__dist_reg_r2_10` | 0.01126 | 0.0059 |
| 4 | `ma_geometry__body` | 0.00826 | 0.0080 |
| 5 | `ma_cross_context__parkinson_20` | 0.00758 | 0.0512 |
| 6 | `ma_cross_context__dist_high_w1` | 0.00751 | 0.0114 |
| 7 | `ma_cross_context__pos_in_w1` | 0.00481 | 0.0127 |
| 8 | `ma_geometry_ext__dist_curv_10` | 0.00399 | 0.0407 |
| 9 | `ma_geometry__prev_state_len` | 0.00391 | 0.0222 |
| 10 | `ma_geometry__dist_max_20` | 0.00266 | 0.0222 |
| 11 | `ma_geometry__slope_short_r2_10` | 0.00216 | 0.0035 |
| 12 | `ma_geometry__dist_pct_rank_200` | 0.00212 | 0.0349 |
| 13 | `ma_cross_context__cusum_fill_neg_f` | 0.00208 | 0.0202 |
| 14 | `ma_geometry_ext__px_above_short_frac_20` | 0.00196 | 0.0141 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__natr_14` | 5.63 ⚠️ |
| `ma_cross_context__parkinson_20` | 5.53 ⚠️ |
| `ma_cross_context__pos_in_w1` | 4.23 ✅ |
| `ma_geometry__body` | 2.88 ✅ |
| `ma_cross_context__dist_high_w1` | 2.57 ✅ |
| `ma_geometry__close_pos_in_bar` | 2.11 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.92 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.74 ✅ |
| `ma_geometry_ext__dist_curv_10` | 1.73 ✅ |
| `ma_geometry__dist_max_20` | 1.55 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.23 ✅ |
| `ma_geometry__prev_state_len` | 1.18 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.15 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02915, top_mi=0.0512, max_vif=5.63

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

![joint_ma_cross_context_natr_14](plots/joint_ma_cross_context_natr_14.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)

![joint_ma_geometry_ext_dist_reg_r2_10](plots/joint_ma_geometry_ext_dist_reg_r2_10.png)
