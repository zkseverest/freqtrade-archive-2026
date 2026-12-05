# Feature Lab: pp_hbar_fa_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__pos_in_m1` | 0.01337 | 0.0339 |
| 2 | `ma_cross_context__vol_rank_200` | 0.01095 | 0.0437 |
| 3 | `ma_geometry__dist_lag3` | 0.00518 | 0.0260 |
| 4 | `ma_cross_context__cusum_align_f_s` | 0.00513 | 0.0059 |
| 5 | `ma_geometry__upper_wick` | 0.00436 | 0.0172 |
| 6 | `ma_geometry__dist_z_50` | 0.00399 | 0.0000 |
| 7 | `ma_cross_context__adx_slope_5` | 0.00395 | 0.0094 |
| 8 | `ma_geometry__lower_wick` | 0.00251 | 0.0000 |
| 9 | `ma_cross_context__bars_since_high_w1` | 0.00233 | 0.0266 |
| 10 | `ma_cross_context__expansion_age` | 0.00226 | 0.0139 |
| 11 | `ma_geometry_ext__bars_to_cross_est` | 0.00188 | 0.0237 |
| 12 | `ma_geometry_ext__slope_short_std_20` | 0.00168 | 0.0089 |
| 13 | `ma_cross_context__cusum_dir_agree` | 0.00091 | 0.0011 |
| 14 | `ma_cross_context__dist_high_w2` | 0.00074 | 0.0357 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_z_50` | 2.31 ✅ |
| `ma_cross_context__dist_high_w2` | 2.16 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.83 ✅ |
| `ma_cross_context__pos_in_m1` | 1.75 ✅ |
| `ma_geometry__dist_lag3` | 1.49 ✅ |
| `ma_cross_context__vol_rank_200` | 1.40 ✅ |
| `ma_cross_context__expansion_age` | 1.32 ✅ |
| `ma_cross_context__adx_slope_5` | 1.12 ✅ |
| `ma_cross_context__cusum_dir_agree` | 1.12 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.11 ✅ |
| `ma_geometry__lower_wick` | 1.05 ✅ |
| `ma_geometry__upper_wick` | 1.04 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.03 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01337, top_mi=0.0437, max_vif=2.31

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

![joint_ma_cross_context_pos_in_m1](plots/joint_ma_cross_context_pos_in_m1.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_dist_lag3](plots/joint_ma_geometry_dist_lag3.png)
