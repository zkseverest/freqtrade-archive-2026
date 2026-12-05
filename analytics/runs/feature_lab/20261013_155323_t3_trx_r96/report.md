# Feature Lab: t3_trx_r96

**Target:** `ma_cross_outcome` {'horizon': 96, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `TRX/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__di_minus` | 0.01181 | 0.0606 |
| 2 | `ma_cross_context__rvol_ratio_10_50` | 0.00885 | 0.0877 |
| 3 | `ma_cross_context__pos_in_w1` | 0.00636 | 0.0103 |
| 4 | `ma_cross_context__dist_low_m1` | 0.00626 | 0.0893 |
| 5 | `ma_cross_context__cusum_rate_96` | 0.00557 | 0.0740 |
| 6 | `ma_cross_context__cusum_fill_neg_f` | 0.00548 | 0.0105 |
| 7 | `ma_geometry_ext__ribbon_width` | 0.00403 | 0.0163 |
| 8 | `ma_cross_context__adx_rank_200` | 0.00328 | 0.0393 |
| 9 | `ma_cross_context__adx_14` | 0.00246 | 0.0584 |
| 10 | `ma_cross_context__cusum_align_f_s` | 0.00238 | 0.0259 |
| 11 | `ma_cross_context__atr_ratio_7_28` | 0.00219 | 0.0473 |
| 12 | `ma_cross_context__pos_in_m1` | 0.00196 | 0.0534 |
| 13 | `ma_geometry_ext__slope_short_std_20` | 0.00170 | 0.0178 |
| 14 | `ma_cross_context__dist_low_w1` | 0.00133 | 0.0429 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__adx_14` | 4.56 ✅ |
| `ma_cross_context__pos_in_w1` | 3.95 ✅ |
| `ma_cross_context__adx_rank_200` | 3.74 ✅ |
| `ma_cross_context__dist_low_w1` | 3.44 ✅ |
| `ma_cross_context__pos_in_m1` | 2.86 ✅ |
| `ma_cross_context__dist_low_m1` | 2.86 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.54 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.27 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 2.19 ✅ |
| `ma_cross_context__di_minus` | 2.06 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.81 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.24 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.14 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01181, top_mi=0.0893, max_vif=4.56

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

![joint_ma_cross_context_pos_in_w1](plots/joint_ma_cross_context_pos_in_w1.png)

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)
