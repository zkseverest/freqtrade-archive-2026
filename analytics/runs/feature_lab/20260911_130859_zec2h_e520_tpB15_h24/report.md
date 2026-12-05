# Feature Lab: zec2h_e520_tpB15_h24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 6.0, 'mode': 'tp_first', 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `ZEC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **15**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_rank_200` | 0.02424 | 0.0082 |
| 2 | `ma_cross_context__rvol_ratio_10_50` | 0.01298 | 0.0038 |
| 3 | `ma_cross_context__dist_high_w1` | 0.01149 | 0.0065 |
| 4 | `ma_cross_context__adx_14` | 0.00931 | 0.0061 |
| 5 | `ma_cross_context__gap_high_w1_m1` | 0.00798 | 0.0313 |
| 6 | `ma_cross_context__bb_width_20` | 0.00682 | 0.0267 |
| 7 | `ma_cross_context__pos_in_m1` | 0.00422 | 0.0196 |
| 8 | `ma_geometry__prev_state_len` | 0.00367 | 0.0031 |
| 9 | `ma_cross_context__atr_change_10` | 0.00322 | 0.0065 |
| 10 | `ma_geometry__slope_short_r2_10` | 0.00309 | 0.0000 |
| 11 | `ma_geometry__dist_lag1` | 0.00261 | 0.0029 |
| 12 | `ma_geometry__efficiency_20` | 0.00251 | 0.0050 |
| 13 | `ma_cross_context__cusum_net_s` | 0.00221 | 0.0102 |
| 14 | `ma_geometry__dist_min_20` | 0.00191 | 0.0000 |
| 15 | `ma_cross_context__parkinson_20` | 0.00171 | 0.0068 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 5.15 ⚠️ |
| `ma_cross_context__parkinson_20` | 5.15 ⚠️ |
| `ma_cross_context__pos_in_m1` | 3.47 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 3.08 ✅ |
| `ma_geometry__dist_min_20` | 2.85 ✅ |
| `ma_cross_context__dist_high_w1` | 2.69 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.13 ✅ |
| `ma_cross_context__cusum_net_s` | 2.06 ✅ |
| `ma_cross_context__atr_change_10` | 2.00 ✅ |
| `ma_geometry__dist_lag1` | 1.97 ✅ |
| `ma_cross_context__vol_rank_200` | 1.89 ✅ |
| `ma_cross_context__adx_14` | 1.46 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.19 ✅ |
| `ma_geometry__prev_state_len` | 1.17 ✅ |
| `ma_geometry__efficiency_20` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=15, top_perm=0.02424, top_mi=0.0313, max_vif=5.15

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

![joint_ma_cross_context_dist_high_w1](plots/joint_ma_cross_context_dist_high_w1.png)

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
