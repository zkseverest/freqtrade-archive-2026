# Feature Lab: fn_BNB_sl14

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'margin', 'short': 8, 'long': 34, 'kind': 'ema'}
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
| 1 | `ma_cross_context__parkinson_20` | 0.02370 | 0.0216 |
| 2 | `ma_geometry__lower_wick` | 0.01526 | 0.0000 |
| 3 | `ma_cross_context__vol_rank_200` | 0.00785 | 0.0557 |
| 4 | `ma_cross_context__adx_fast_slow` | 0.00639 | 0.0046 |
| 5 | `ma_geometry__dist_lag5` | 0.00539 | 0.0130 |
| 6 | `ma_cross_context__bb_width_20` | 0.00531 | 0.0633 |
| 7 | `ma_geometry__dist_lag1` | 0.00496 | 0.0000 |
| 8 | `ma_geometry_ext__ribbon_width` | 0.00447 | 0.0118 |
| 9 | `ma_cross_context__cusum_rate_96` | 0.00423 | 0.0015 |
| 10 | `ma_geometry__dist_z_50` | 0.00199 | 0.0000 |
| 11 | `ma_cross_context__cusum_last_sign_s` | 0.00168 | 0.0326 |
| 12 | `ma_cross_context__cusum_fill_pos_s` | 0.00142 | 0.0083 |
| 13 | `ma_cross_context__dist_high_w1` | 0.00142 | 0.0423 |
| 14 | `ma_cross_context__adx_rank_200` | 0.00131 | 0.0213 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 6.33 ⚠️ |
| `ma_cross_context__parkinson_20` | 6.12 ⚠️ |
| `ma_geometry__dist_lag5` | 2.66 ✅ |
| `ma_geometry__dist_lag1` | 2.57 ✅ |
| `ma_cross_context__vol_rank_200` | 2.28 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.98 ✅ |
| `ma_geometry__dist_z_50` | 1.90 ✅ |
| `ma_cross_context__dist_high_w1` | 1.79 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.61 ✅ |
| `ma_cross_context__adx_rank_200` | 1.53 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.51 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.47 ✅ |
| `ma_cross_context__cusum_last_sign_s` | 1.45 ✅ |
| `ma_geometry__lower_wick` | 1.16 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02370, top_mi=0.0633, max_vif=6.33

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

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
