# Feature Lab: t2_qtum_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_cross_context__bb_width_20` | 0.02121 | 0.0300 |
| 2 | `ma_geometry__dist_acc` | 0.01779 | 0.0368 |
| 3 | `ma_geometry__body_to_range` | 0.01377 | 0.0022 |
| 4 | `ma_cross_context__cusum_align_f_s` | 0.01209 | 0.0014 |
| 5 | `ma_geometry__slope_short_10` | 0.01173 | 0.0176 |
| 6 | `ma_cross_context__cusum_fill_neg_s` | 0.01070 | 0.0408 |
| 7 | `ma_geometry__upper_wick` | 0.01041 | 0.0206 |
| 8 | `ma_cross_context__parkinson_20` | 0.01030 | 0.0264 |
| 9 | `ma_cross_context__adx_rank_200` | 0.00925 | 0.0213 |
| 10 | `ma_geometry__bar_range` | 0.00873 | 0.0270 |
| 11 | `ma_cross_context__pos_in_m1` | 0.00575 | 0.0053 |
| 12 | `ma_cross_context__bb_width_rank_200` | 0.00566 | 0.0073 |
| 13 | `ma_geometry_ext__ma_long_env_pos` | 0.00506 | 0.0476 |
| 14 | `ma_cross_context__adx_14` | 0.00430 | 0.0133 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 5.42 ⚠️ |
| `ma_cross_context__adx_14` | 4.30 ✅ |
| `ma_cross_context__adx_rank_200` | 3.98 ✅ |
| `ma_cross_context__parkinson_20` | 3.80 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.28 ✅ |
| `ma_geometry_ext__ma_long_env_pos` | 2.09 ✅ |
| `ma_geometry__dist_acc` | 1.56 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.55 ✅ |
| `ma_geometry__upper_wick` | 1.54 ✅ |
| `ma_geometry__bar_range` | 1.53 ✅ |
| `ma_geometry__body_to_range` | 1.47 ✅ |
| `ma_cross_context__pos_in_m1` | 1.23 ✅ |
| `ma_geometry__slope_short_10` | 1.20 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02121, top_mi=0.0476, max_vif=5.42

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

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)

![joint_ma_geometry_dist_acc](plots/joint_ma_geometry_dist_acc.png)
