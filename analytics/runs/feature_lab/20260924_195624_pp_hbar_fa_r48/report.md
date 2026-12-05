# Feature Lab: pp_hbar_fa_r48

**Target:** `ma_cross_outcome` {'horizon': 48, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__cusum_fill_pos_s` | 0.01637 | 0.0363 |
| 2 | `ma_cross_context__parkinson_20` | 0.01273 | 0.9672 |
| 3 | `ma_cross_context__vol_rank_200` | 0.01162 | 0.2434 |
| 4 | `ma_geometry_ext__dist_reg_r2_10` | 0.00972 | 0.0076 |
| 5 | `ma_cross_context__adx_slope_5` | 0.00651 | 0.0312 |
| 6 | `ma_geometry__upper_wick` | 0.00617 | 0.0134 |
| 7 | `ma_cross_context__adx_14` | 0.00391 | 0.0157 |
| 8 | `ma_geometry__slope_short_streak` | 0.00274 | 0.0224 |
| 9 | `ma_cross_context__bb_width_20` | 0.00266 | 0.4090 |
| 10 | `ma_cross_context__adx_rank_200` | 0.00207 | 0.0408 |
| 11 | `ma_geometry_ext__px_above_short_frac_20` | 0.00178 | 0.0347 |
| 12 | `ma_cross_context__pos_in_m1` | 0.00172 | 0.0527 |
| 13 | `ma_cross_context__squeeze_age` | 0.00159 | 0.0332 |
| 14 | `ma_cross_context__bb_width_rank_200` | 0.00148 | 0.1101 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 6.08 ⚠️ |
| `ma_cross_context__adx_14` | 4.61 ✅ |
| `ma_cross_context__bb_width_rank_200` | 4.56 ✅ |
| `ma_cross_context__parkinson_20` | 4.32 ✅ |
| `ma_cross_context__adx_rank_200` | 4.08 ✅ |
| `ma_cross_context__vol_rank_200` | 2.97 ✅ |
| `ma_cross_context__squeeze_age` | 1.44 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.19 ✅ |
| `ma_geometry__slope_short_streak` | 1.16 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.15 ✅ |
| `ma_cross_context__pos_in_m1` | 1.13 ✅ |
| `ma_cross_context__adx_slope_5` | 1.10 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.09 ✅ |
| `ma_geometry__upper_wick` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01637, top_mi=0.9672, max_vif=6.08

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

![joint_ma_cross_context_cusum_fill_pos_s](plots/joint_ma_cross_context_cusum_fill_pos_s.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
