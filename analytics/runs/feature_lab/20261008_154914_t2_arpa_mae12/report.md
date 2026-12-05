# Feature Lab: t2_arpa_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `ARPA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_rank_200` | 0.01078 | 0.0129 |
| 2 | `ma_cross_context__rvol_ratio_10_50` | 0.01059 | 0.0067 |
| 3 | `ma_geometry__dist_std_20` | 0.01019 | 0.0240 |
| 4 | `ma_geometry__prev_state_len` | 0.00999 | 0.0400 |
| 5 | `ma_cross_context__dist_low_w1` | 0.00918 | 0.0159 |
| 6 | `ma_geometry__dist_lag5` | 0.00857 | 0.0000 |
| 7 | `ma_cross_context__cusum_net_s` | 0.00809 | 0.0095 |
| 8 | `ma_geometry__slope_short_r2_10` | 0.00519 | 0.0000 |
| 9 | `ma_geometry__slope_short_streak` | 0.00424 | 0.0070 |
| 10 | `ma_cross_context__dist_high_w1` | 0.00372 | 0.0222 |
| 11 | `ma_geometry__close_pos_in_bar` | 0.00298 | 0.0121 |
| 12 | `ma_cross_context__cusum_dir_agree` | 0.00278 | 0.0053 |
| 13 | `ma_cross_context__cusum_rate_96` | 0.00275 | 0.0052 |
| 14 | `ma_geometry__n_cross_100` | 0.00248 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag5` | 2.22 ✅ |
| `ma_geometry__slope_short_streak` | 1.96 ✅ |
| `ma_cross_context__cusum_net_s` | 1.89 ✅ |
| `ma_cross_context__vol_rank_200` | 1.70 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.67 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.63 ✅ |
| `ma_cross_context__dist_high_w1` | 1.55 ✅ |
| `ma_geometry__dist_std_20` | 1.46 ✅ |
| `ma_cross_context__dist_low_w1` | 1.38 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.38 ✅ |
| `ma_geometry__prev_state_len` | 1.26 ✅ |
| `ma_cross_context__cusum_dir_agree` | 1.20 ✅ |
| `ma_geometry__n_cross_100` | 1.19 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01078, top_mi=0.0400, max_vif=2.22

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

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)
