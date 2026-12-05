# Feature Lab: t2_qtum_mae18

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_geometry__dist_acc` | 0.01560 | 0.0000 |
| 2 | `ma_cross_context__natr_14` | 0.00865 | 0.0302 |
| 3 | `ma_cross_context__di_minus` | 0.00821 | 0.0036 |
| 4 | `ma_cross_context__bb_width_rank_200` | 0.00786 | 0.0159 |
| 5 | `ma_cross_context__vol_rank_200` | 0.00773 | 0.0071 |
| 6 | `ma_cross_context__bb_width_20` | 0.00665 | 0.0489 |
| 7 | `ma_cross_context__dist_high_m1` | 0.00486 | 0.0360 |
| 8 | `ma_geometry__bar_above_long` | 0.00400 | 0.0145 |
| 9 | `ma_geometry_ext__xlong_slope_20` | 0.00353 | 0.0104 |
| 10 | `ma_cross_context__cusum_flips_96` | 0.00352 | 0.0052 |
| 11 | `ma_cross_context__pos_in_w1` | 0.00329 | 0.0243 |
| 12 | `ma_geometry_ext__curv_long_10` | 0.00328 | 0.0124 |
| 13 | `ma_cross_context__vol_x_adx` | 0.00318 | 0.0119 |
| 14 | `ma_geometry__slope_short_10` | 0.00311 | 0.0336 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 6.96 ⚠️ |
| `ma_cross_context__natr_14` | 5.78 ⚠️ |
| `ma_cross_context__bb_width_rank_200` | 4.50 ✅ |
| `ma_cross_context__vol_rank_200` | 4.47 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 2.76 ✅ |
| `ma_cross_context__pos_in_w1` | 2.47 ✅ |
| `ma_cross_context__vol_x_adx` | 2.25 ✅ |
| `ma_cross_context__di_minus` | 2.14 ✅ |
| `ma_geometry__bar_above_long` | 2.07 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.95 ✅ |
| `ma_cross_context__dist_high_m1` | 1.82 ✅ |
| `ma_geometry__dist_acc` | 1.56 ✅ |
| `ma_geometry__slope_short_10` | 1.43 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.24 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01560, top_mi=0.0489, max_vif=6.96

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

![joint_ma_cross_context_di_minus](plots/joint_ma_cross_context_di_minus.png)

![joint_ma_cross_context_natr_14](plots/joint_ma_cross_context_natr_14.png)

![joint_ma_geometry_dist_acc](plots/joint_ma_geometry_dist_acc.png)
