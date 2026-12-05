# Feature Lab: t3_bnb_mae18

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'ema'}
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
| 1 | `ma_cross_context__parkinson_20` | 0.02560 | 0.0400 |
| 2 | `ma_cross_context__dist_low_m1` | 0.02028 | 0.0541 |
| 3 | `ma_cross_context__vol_rank_200` | 0.00918 | 0.0468 |
| 4 | `ma_geometry__dist_std_20` | 0.00822 | 0.0393 |
| 5 | `ma_cross_context__di_plus` | 0.00812 | 0.0470 |
| 6 | `ma_cross_context__cusum_rate_96` | 0.00473 | 0.0213 |
| 7 | `ma_geometry_ext__bars_to_cross_est` | 0.00443 | 0.0366 |
| 8 | `ma_geometry__slope_long_r2_20` | 0.00379 | 0.0082 |
| 9 | `ma_geometry__n_cross_100` | 0.00310 | 0.0000 |
| 10 | `ma_geometry__efficiency_20` | 0.00242 | 0.0000 |
| 11 | `ma_cross_context__dist_low_w1` | 0.00215 | 0.0468 |
| 12 | `ma_cross_context__cusum_fill_pos_f` | 0.00145 | 0.0367 |
| 13 | `ma_geometry__prev_state_len` | 0.00109 | 0.0420 |
| 14 | `ma_cross_context__cusum_last_sign_s` | 0.00064 | 0.0166 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_rank_200` | 2.27 ✅ |
| `ma_geometry__prev_state_len` | 2.08 ✅ |
| `ma_cross_context__parkinson_20` | 1.66 ✅ |
| `ma_cross_context__dist_low_w1` | 1.61 ✅ |
| `ma_geometry__n_cross_100` | 1.51 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.50 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.48 ✅ |
| `ma_geometry__dist_std_20` | 1.32 ✅ |
| `ma_cross_context__di_plus` | 1.29 ✅ |
| `ma_geometry__efficiency_20` | 1.29 ✅ |
| `ma_cross_context__dist_low_m1` | 1.15 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.10 ✅ |
| `ma_cross_context__cusum_last_sign_s` | 1.06 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02560, top_mi=0.0541, max_vif=2.27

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

![joint_ma_cross_context_dist_low_m1](plots/joint_ma_cross_context_dist_low_m1.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
