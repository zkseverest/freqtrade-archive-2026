# Feature Lab: t3_link_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'sma'}
**Pair:** `LINK/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **92**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__dist_std_20` | 0.01202 | 0.0092 |
| 2 | `ma_geometry__dist_pct_rank_200` | 0.00405 | 0.0000 |
| 3 | `ma_geometry__body` | 0.00388 | 0.0000 |
| 4 | `ma_cross_context__cusum_fill_pos_s` | 0.00375 | 0.0055 |
| 5 | `ma_cross_context__di_minus` | 0.00325 | 0.0516 |
| 6 | `ma_geometry_ext__px_above_short_frac_20` | 0.00311 | 0.0036 |
| 7 | `ma_geometry__dist` | 0.00305 | 0.0000 |
| 8 | `ma_cross_context__bb_width_20` | 0.00291 | 0.0035 |
| 9 | `ma_cross_context__cusum_fill_pos_f` | 0.00274 | 0.0595 |
| 10 | `ma_geometry__dist_lag5` | 0.00254 | 0.0000 |
| 11 | `ma_cross_context__pos_in_w2` | 0.00227 | 0.0345 |
| 12 | `ma_cross_context__gap_high_w1_m1` | 0.00192 | 0.0373 |
| 13 | `ma_geometry__slope_long_r2_20` | 0.00185 | 0.0136 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist` | 3.09 ✅ |
| `ma_geometry__dist_lag5` | 2.81 ✅ |
| `ma_cross_context__di_minus` | 2.52 ✅ |
| `ma_cross_context__pos_in_w2` | 2.00 ✅ |
| `ma_geometry__body` | 1.54 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.52 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.51 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.30 ✅ |
| `ma_cross_context__bb_width_20` | 1.26 ✅ |
| `ma_geometry__dist_std_20` | 1.21 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.21 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.19 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01202, top_mi=0.0595, max_vif=3.09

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

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)

![joint_ma_geometry_dist_pct_rank_200](plots/joint_ma_geometry_dist_pct_rank_200.png)

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)
