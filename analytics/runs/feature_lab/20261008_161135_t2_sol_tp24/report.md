# Feature Lab: t2_sol_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 12, 'long': 48, 'kind': 'ema'}
**Pair:** `SOL/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **88**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.07133 | 0.0143 |
| 2 | `ma_geometry__slope_long_r2_20` | 0.03102 | 0.0000 |
| 3 | `ma_cross_context__bb_width_rank_200` | 0.03029 | 0.0016 |
| 4 | `ma_cross_context__dist_high_w2` | 0.01772 | 0.0117 |
| 5 | `ma_cross_context__vol_rank_200` | 0.01525 | 0.0008 |
| 6 | `ma_geometry__slope_long_10` | 0.01291 | 0.0000 |
| 7 | `ma_cross_context__gap_low_w1_m1` | 0.01245 | 0.0185 |
| 8 | `ma_cross_context__pos_in_m1` | 0.01210 | 0.0098 |
| 9 | `ma_cross_context__cusum_bars_since_s` | 0.01049 | 0.0016 |
| 10 | `ma_cross_context__di_minus` | 0.00923 | 0.0198 |
| 11 | `ma_geometry_ext__dist_curv_10` | 0.00919 | 0.0285 |
| 12 | `ma_cross_context__cusum_net_f` | 0.00785 | 0.0180 |
| 13 | `ma_geometry__dist_lag1` | 0.00754 | 0.0000 |
| 14 | `ma_cross_context__bars_since_high_w1` | 0.00676 | 0.0407 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__dist_curv_10` | 4.00 ✅ |
| `ma_geometry__dist_lag1` | 3.01 ✅ |
| `ma_cross_context__di_minus` | 2.89 ✅ |
| `ma_cross_context__vol_rank_200` | 2.84 ✅ |
| `ma_cross_context__pos_in_m1` | 2.84 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 2.78 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.54 ✅ |
| `ma_cross_context__dist_high_w2` | 1.61 ✅ |
| `ma_cross_context__parkinson_20` | 1.55 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.43 ✅ |
| `ma_geometry__slope_long_10` | 1.38 ✅ |
| `ma_cross_context__cusum_net_f` | 1.33 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.22 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.07133, top_mi=0.0407, max_vif=4.00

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

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
