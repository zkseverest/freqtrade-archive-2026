# Feature Lab: pp_hbar_fa_slf6

**Target:** `ma_cross_stop_survival` {'horizon': 6, 'sl_mult': 1.5, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__upper_wick` | 0.01095 | 0.0000 |
| 2 | `ma_cross_context__vol_rank_200` | 0.00843 | 0.0322 |
| 3 | `ma_cross_context__di_minus` | 0.00396 | 0.0006 |
| 4 | `ma_geometry__dist_lag3` | 0.00328 | 0.0118 |
| 5 | `ma_cross_context__cusum_fill_neg_f` | 0.00315 | 0.0159 |
| 6 | `ma_cross_context__rvol_ratio_10_50` | 0.00277 | 0.0081 |
| 7 | `ma_geometry__slope_short_streak` | 0.00268 | 0.0052 |
| 8 | `ma_geometry_ext__bars_to_cross_est` | 0.00264 | 0.0127 |
| 9 | `ma_cross_context__atr_ratio_7_28` | 0.00246 | 0.0053 |
| 10 | `ma_geometry__efficiency_20` | 0.00201 | 0.0170 |
| 11 | `ma_geometry__dist_pct_rank_200` | 0.00192 | 0.0000 |
| 12 | `ma_geometry__dist_std_20` | 0.00187 | 0.0003 |
| 13 | `ma_geometry__dist_z_50` | 0.00179 | 0.0000 |
| 14 | `ma_cross_context__cusum_align_f_s` | 0.00171 | 0.0071 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__rvol_ratio_10_50` | 2.16 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 2.08 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.95 ✅ |
| `ma_geometry__dist_lag3` | 1.79 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.57 ✅ |
| `ma_geometry__dist_z_50` | 1.49 ✅ |
| `ma_cross_context__vol_rank_200` | 1.46 ✅ |
| `ma_geometry__slope_short_streak` | 1.43 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.30 ✅ |
| `ma_geometry__dist_std_20` | 1.24 ✅ |
| `ma_cross_context__di_minus` | 1.19 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.14 ✅ |
| `ma_geometry__upper_wick` | 1.09 ✅ |
| `ma_geometry__efficiency_20` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01095, top_mi=0.0322, max_vif=2.16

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
