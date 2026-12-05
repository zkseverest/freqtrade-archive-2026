# Feature Lab: pp_hbar_fa_mae4

**Target:** `ma_cross_quality` {'horizon': 4, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **12**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__di_minus` | 0.01121 | 0.0323 |
| 2 | `ma_cross_context__cusum_fill_neg_s` | 0.00995 | 0.0364 |
| 3 | `ma_geometry__upper_wick` | 0.00986 | 0.0172 |
| 4 | `ma_cross_context__pos_in_m1` | 0.00957 | 0.0125 |
| 5 | `ma_cross_context__dist_high_w1` | 0.00922 | 0.0208 |
| 6 | `ma_cross_context__dist_low_w1` | 0.00801 | 0.0293 |
| 7 | `ma_geometry__dist_lag5` | 0.00520 | 0.0068 |
| 8 | `ma_geometry__dist_lag1` | 0.00484 | 0.0459 |
| 9 | `ma_cross_context__cusum_flips_96` | 0.00448 | 0.0082 |
| 10 | `ma_geometry__lower_wick` | 0.00395 | 0.0082 |
| 11 | `ma_cross_context__bb_pos_20` | 0.00244 | 0.0156 |
| 12 | `ma_geometry_ext__xlong_slope_20` | 0.00236 | 0.0179 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__xlong_slope_20` | 5.55 ⚠️ |
| `ma_cross_context__bb_pos_20` | 3.80 ✅ |
| `ma_cross_context__dist_high_w1` | 2.93 ✅ |
| `ma_geometry__dist_lag1` | 2.80 ✅ |
| `ma_cross_context__di_minus` | 2.29 ✅ |
| `ma_geometry__dist_lag5` | 2.06 ✅ |
| `ma_cross_context__dist_low_w1` | 1.88 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.82 ✅ |
| `ma_cross_context__pos_in_m1` | 1.62 ✅ |
| `ma_geometry__lower_wick` | 1.16 ✅ |
| `ma_geometry__upper_wick` | 1.05 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=12, top_perm=0.01121, top_mi=0.0459, max_vif=5.55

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

![joint_ma_cross_context_cusum_fill_neg_s](plots/joint_ma_cross_context_cusum_fill_neg_s.png)

![joint_ma_cross_context_di_minus](plots/joint_ma_cross_context_di_minus.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
