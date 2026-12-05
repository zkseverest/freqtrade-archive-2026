# Feature Lab: pp_hbar_fa_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.02138 | 0.2196 |
| 2 | `ma_cross_context__parkinson_20` | 0.01911 | 0.8042 |
| 3 | `ma_cross_context__bb_width_rank_200` | 0.00745 | 0.0828 |
| 4 | `ma_cross_context__cusum_fill_pos_s` | 0.00716 | 0.0129 |
| 5 | `ma_cross_context__range_w1` | 0.00636 | 0.0181 |
| 6 | `ma_geometry__dist_std_20` | 0.00384 | 0.0072 |
| 7 | `ma_geometry_ext__slope_short_std_20` | 0.00377 | 0.0044 |
| 8 | `ma_cross_context__di_ratio` | 0.00344 | 0.0295 |
| 9 | `ma_cross_context__atr_ratio_7_28` | 0.00170 | 0.0227 |
| 10 | `ma_cross_context__cusum_net_s` | 0.00163 | 0.0230 |
| 11 | `ma_cross_context__cusum_net_f` | 0.00160 | 0.0031 |
| 12 | `ma_cross_context__bb_width_20` | 0.00157 | 0.3558 |
| 13 | `ma_cross_context__dist_low_w2` | 0.00139 | 0.0097 |
| 14 | `ma_geometry_ext__px_vs_mid` | 0.00098 | 0.0091 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 5.98 ⚠️ |
| `ma_cross_context__cusum_net_s` | 5.61 ⚠️ |
| `ma_cross_context__bb_width_rank_200` | 4.64 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 4.47 ✅ |
| `ma_cross_context__parkinson_20` | 4.44 ✅ |
| `ma_cross_context__vol_rank_200` | 3.37 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 2.99 ✅ |
| `ma_geometry__dist_std_20` | 2.85 ✅ |
| `ma_geometry_ext__px_vs_mid` | 2.64 ✅ |
| `ma_cross_context__di_ratio` | 1.65 ✅ |
| `ma_cross_context__range_w1` | 1.52 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.48 ✅ |
| `ma_cross_context__dist_low_w2` | 1.48 ✅ |
| `ma_cross_context__cusum_net_f` | 1.29 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02138, top_mi=0.8042, max_vif=5.98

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

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
