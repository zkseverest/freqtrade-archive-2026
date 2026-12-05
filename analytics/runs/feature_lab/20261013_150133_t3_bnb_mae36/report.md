# Feature Lab: t3_bnb_mae36

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `BNB/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **89**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_rank_200` | 0.03187 | 0.0434 |
| 2 | `ma_cross_context__parkinson_20` | 0.02176 | 0.0363 |
| 3 | `ma_geometry__dist_lag5` | 0.01803 | 0.0033 |
| 4 | `ma_geometry__lower_wick` | 0.01720 | 0.0000 |
| 5 | `ma_cross_context__dist_low_w1` | 0.00854 | 0.0030 |
| 6 | `ma_cross_context__adx_rank_200` | 0.00819 | 0.0288 |
| 7 | `ma_geometry__prev_state_len` | 0.00627 | 0.0170 |
| 8 | `ma_cross_context__cusum_fill_pos_f` | 0.00487 | 0.0128 |
| 9 | `ma_cross_context__vol_x_adx` | 0.00482 | 0.0235 |
| 10 | `ma_geometry__dist_std_20` | 0.00481 | 0.0022 |
| 11 | `ma_cross_context__range_m1_over_w1` | 0.00395 | 0.0293 |
| 12 | `ma_cross_context__cusum_flips_96` | 0.00387 | 0.0459 |
| 13 | `ma_cross_context__bb_width_20` | 0.00216 | 0.0222 |
| 14 | `ma_cross_context__gap_high_w1_m1` | 0.00180 | 0.0104 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 8.78 ⚠️ |
| `ma_cross_context__parkinson_20` | 7.31 ⚠️ |
| `ma_cross_context__vol_x_adx` | 6.78 ⚠️ |
| `ma_cross_context__vol_rank_200` | 4.34 ✅ |
| `ma_cross_context__adx_rank_200` | 3.75 ✅ |
| `ma_cross_context__range_m1_over_w1` | 2.41 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 2.05 ✅ |
| `ma_cross_context__dist_low_w1` | 2.04 ✅ |
| `ma_geometry__dist_std_20` | 2.02 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.39 ✅ |
| `ma_geometry__dist_lag5` | 1.39 ✅ |
| `ma_geometry__prev_state_len` | 1.16 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.12 ✅ |
| `ma_geometry__lower_wick` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03187, top_mi=0.0459, max_vif=8.78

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_dist_lag5](plots/joint_ma_geometry_dist_lag5.png)
