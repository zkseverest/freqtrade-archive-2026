# Feature Lab: pp_bch_fa_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.01361 | 0.0165 |
| 2 | `ma_cross_context__dist_low_w2` | 0.01309 | 0.0026 |
| 3 | `ma_geometry__dist_lag1` | 0.01205 | 0.0043 |
| 4 | `ma_cross_context__dist_high_m1` | 0.00955 | 0.0004 |
| 5 | `ma_geometry_ext__ribbon_width` | 0.00885 | 0.0092 |
| 6 | `ma_cross_context__bb_width_rank_200` | 0.00881 | 0.0031 |
| 7 | `ma_cross_context__bb_width_20` | 0.00876 | 0.0128 |
| 8 | `ma_cross_context__dist_high_w1` | 0.00733 | 0.0045 |
| 9 | `ma_geometry_ext__px_vs_xlong` | 0.00732 | 0.0036 |
| 10 | `ma_cross_context__bars_since_low_w1` | 0.00626 | 0.0125 |
| 11 | `ma_cross_context__cusum_fill_pos_s` | 0.00624 | 0.0134 |
| 12 | `ma_cross_context__vol_rank_200` | 0.00574 | 0.0272 |
| 13 | `ma_geometry__slope_long_10` | 0.00527 | 0.0092 |
| 14 | `ma_cross_context__squeeze_age` | 0.00475 | 0.0060 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 5.85 ⚠️ |
| `ma_cross_context__parkinson_20` | 4.18 ✅ |
| `ma_cross_context__bb_width_rank_200` | 4.05 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 4.01 ✅ |
| `ma_geometry__dist_lag1` | 3.01 ✅ |
| `ma_geometry__slope_long_10` | 2.82 ✅ |
| `ma_cross_context__vol_rank_200` | 2.73 ✅ |
| `ma_cross_context__dist_high_w1` | 2.25 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.73 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.63 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.50 ✅ |
| `ma_cross_context__dist_low_w2` | 1.49 ✅ |
| `ma_cross_context__squeeze_age` | 1.47 ✅ |
| `ma_cross_context__dist_high_m1` | 1.44 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01361, top_mi=0.0272, max_vif=5.85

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

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_dist_lag1](plots/joint_ma_geometry_dist_lag1.png)
