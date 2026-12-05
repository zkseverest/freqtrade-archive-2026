# Feature Lab: t2_qtum_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.03475 | 0.0348 |
| 2 | `ma_geometry__body` | 0.01004 | 0.0143 |
| 3 | `ma_geometry__slope_short_r2_10` | 0.00777 | 0.0000 |
| 4 | `ma_cross_context__natr_14` | 0.00651 | 0.0107 |
| 5 | `ma_geometry__upper_wick` | 0.00614 | 0.0000 |
| 6 | `ma_geometry_ext__px_above_short_frac_20` | 0.00457 | 0.0049 |
| 7 | `ma_cross_context__bb_width_rank_200` | 0.00440 | 0.0020 |
| 8 | `ma_geometry_ext__px_above_long_frac_50` | 0.00381 | 0.0056 |
| 9 | `ma_cross_context__bb_width_20` | 0.00351 | 0.0208 |
| 10 | `ma_geometry__bar_range` | 0.00316 | 0.0074 |
| 11 | `ma_geometry__px_vs_short_pct` | 0.00253 | 0.0000 |
| 12 | `ma_cross_context__dist_high_m1` | 0.00250 | 0.0147 |
| 13 | `ma_geometry__lower_wick` | 0.00200 | 0.0198 |
| 14 | `ma_cross_context__gap_low_w1_m1` | 0.00190 | 0.0502 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 7.14 ⚠️ |
| `ma_cross_context__natr_14` | 5.83 ⚠️ |
| `ma_cross_context__bb_width_rank_200` | 4.44 ✅ |
| `ma_cross_context__vol_rank_200` | 3.52 ✅ |
| `ma_geometry__px_vs_short_pct` | 2.20 ✅ |
| `ma_geometry__body` | 2.04 ✅ |
| `ma_cross_context__dist_high_m1` | 1.70 ✅ |
| `ma_geometry__bar_range` | 1.57 ✅ |
| `ma_geometry_ext__px_above_long_frac_50` | 1.53 ✅ |
| `ma_geometry__lower_wick` | 1.39 ✅ |
| `ma_geometry__upper_wick` | 1.24 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.23 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.14 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03475, top_mi=0.0502, max_vif=7.14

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
