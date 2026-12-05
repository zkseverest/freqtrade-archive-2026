# Feature Lab: t3_bnb_slf36

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 8, 'long': 34, 'kind': 'ema'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.02031 | 0.0330 |
| 2 | `ma_cross_context__parkinson_20` | 0.01634 | 0.0000 |
| 3 | `ma_cross_context__cusum_align_f_s` | 0.01087 | 0.0274 |
| 4 | `ma_cross_context__bb_width_20` | 0.01031 | 0.0225 |
| 5 | `ma_cross_context__atr_change_10` | 0.00636 | 0.0266 |
| 6 | `ma_geometry__bar_range` | 0.00601 | 0.0402 |
| 7 | `ma_geometry__dist_pct_rank_200` | 0.00535 | 0.0000 |
| 8 | `ma_geometry__dist_std_20` | 0.00467 | 0.0000 |
| 9 | `ma_cross_context__gap_low_w1_m1` | 0.00384 | 0.0022 |
| 10 | `ma_geometry__slope_long_r2_20` | 0.00379 | 0.0038 |
| 11 | `ma_geometry__approach_gap` | 0.00353 | 0.0089 |
| 12 | `ma_cross_context__bars_since_high_w1` | 0.00298 | 0.0155 |
| 13 | `ma_geometry__body` | 0.00261 | 0.0000 |
| 14 | `ma_cross_context__cusum_fill_neg_f` | 0.00254 | 0.0082 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 9.47 ⚠️ |
| `ma_cross_context__parkinson_20` | 7.69 ⚠️ |
| `ma_geometry__dist_std_20` | 2.19 ✅ |
| `ma_cross_context__vol_rank_200` | 2.03 ✅ |
| `ma_geometry__bar_range` | 2.03 ✅ |
| `ma_geometry__approach_gap` | 1.73 ✅ |
| `ma_cross_context__atr_change_10` | 1.71 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.58 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.28 ✅ |
| `ma_geometry__body` | 1.26 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.25 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.12 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.09 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02031, top_mi=0.0402, max_vif=9.47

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

![joint_ma_cross_context_cusum_align_f_s](plots/joint_ma_cross_context_cusum_align_f_s.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
